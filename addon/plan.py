"""Local ChatGPT plan connection. Access tokens stay in memory. Optional refresh storage uses Keychain."""
import base64, hashlib, hmac, http.server, json, math, secrets, time, threading
import urllib.parse as url, urllib.request as net, urllib.error as errors
import webbrowser

AUTH='https://auth.openai.com'
API='https://api.openai.com/v1'
TOKEN=AUTH+'/api/accounts/oauth/token'
GRANT='chatgpt.tokens.use.direct'
NEW='dynamic_agent_client'
class Problem(Exception): pass
class Reconnect(Problem): pass
def require(ok,msg='Unable to verify sign-in. Please reconnect.'):
    if not ok: raise Problem(msg)

class NoRedirect(net.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None

def fetch(endpoint,form=None,token=None,body=None):
    require(endpoint.startswith((AUTH+'/',API+'/')))
    headers={}
    if token:headers['Authorization']='Bearer '+token
    if form is not None:body=url.urlencode(form)
    if body and not form:headers.update({'Content-Type':'application/json','Accept':'text/event-stream'})
    req=net.Request(endpoint,body.encode() if body else None,headers)
    try:return net.build_opener(NoRedirect).open(req,timeout=120 if token else 18)
    except errors.HTTPError as e:
        if endpoint == TOKEN and form and form.get("grant_type") == "refresh_token" and e.code in (400,401):
            try:
                invalid = json.loads(e.read(8192)).get("error") == "invalid_grant"
            except Exception:
                invalid = False
            e.close()
            if invalid:
                raise Reconnect("Saved session expired. Reconnect your ChatGPT account.") from None
        e.close()
        if e.code==401 and token:
            raise Reconnect("Access expired. Reopen Workbench to renew your session.") from None
        raise Problem({401:'Session expired. Sign in again.',403:'Check eligibility and ChatGPT plan permissions.',429:'Usage or rate limit reached. Check Manage usage and try later.'}.get(e.code,'OpenAI returned HTTP %d. Check sign-in and model availability.'%e.code)) from None
    except OSError:raise Problem('OpenAI connection failed. Check your network.') from None

def read(endpoint,**kw):
    with fetch(endpoint,**kw) as r:return json.load(r)

def b64(b):return base64.urlsafe_b64encode(b).decode().rstrip('=')
def decode(s):return base64.b64decode(s+'='*(-len(s)%4),altchars=b'-_',validate=True)
def integer(s):return int.from_bytes(decode(s),'big')

def verify(jwt,client,nonce,keys):
    # Accept only RS256 with exact EMSA-PKCS1-v1_5 SHA256 encoding (RFC 8017).
    head,payload,sig=jwt.split('.')
    h=json.loads(decode(head))
    require(h.get('alg')=='RS256' and h.get('kid') and not h.get('crit'))
    matching=[k for k in keys if k.get('kid')==h['kid'] and k.get('kty')=='RSA'
              and k.get('use','sig')=='sig' and k.get('alg','RS256')=='RS256']
    require(len(matching)==1)
    k=matching[0]; n=integer(k['n']); exponent=integer(k['e'])
    require(2048<=n.bit_length()<=8192 and exponent==65537)
    size=(n.bit_length()+7)//8
    require(len(decode(sig))==size and integer(sig)<n)
    digest=hashlib.sha256((head+'.'+payload).encode('ascii')).digest()
    info=bytes.fromhex('3031300d060960864801650304020105000420')+digest
    expected=b'\x00\x01'+b'\xff'*(size-len(info)-3)+b'\x00'+info
    require(hmac.compare_digest(pow(integer(sig),exponent,n).to_bytes(size,'big'),expected))
    c=json.loads(decode(payload))
    require(c.get('iss')==AUTH and c.get('aud') in (client,[client]) and c.get('azp',client)==client)
    require(c.get('nonce')==nonce and isinstance(c.get('sub'),str) and c['sub'])
    require(math.isfinite(c['exp']) and c['exp']>time.time() and c.get('nbf',0)<=time.time())
    return c

def callback(state,nonce,verifier,host,client):
    result={}
    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def setup(self):
            self.request.settimeout(3)
            super().setup()
        def do_GET(self):
            p=url.urlsplit(self.path)
            q=url.parse_qs(p.query)
            if self.headers.get('Host')!=address or p.path!='/auth/callback' or q.get('state')!=[state]:
                self.send_error(400);return
            result.update(q)
            self.send_response(200)
            self.send_header('Content-Type','text/plain')
            self.send_header('Cache-Control','no-store')
            self.send_header('Referrer-Policy','no-referrer')
            self.end_headers()
            self.wfile.write(b'Return to Anki Workbench to check the result. You may close this tab.')
    with http.server.HTTPServer(('127.0.0.1',0),Handler) as listener:
        address='127.0.0.1:'+str(listener.server_port)
        uri='http://'+address+'/auth/callback'
        args=dict(client_id=client or NEW,ext_agent_host_id=host,response_type='code',
                  redirect_uri=uri,scope='openid profile email offline_access resource.invoke '+GRANT,
                  resource=API,state=state,nonce=nonce,code_challenge_method='S256',
                  code_challenge=b64(hashlib.sha256(verifier.encode()).digest()))
        if not client:args['agent_name_hint']='Anki Workbench'
        listener.timeout=.4
        require(webbrowser.open(AUTH+'/api/accounts/authorize?'+url.urlencode(args)),'Could not launch the system browser.')
        deadline=time.monotonic()+180
        while not result and time.monotonic()<deadline:listener.handle_request()
    require(result and 'error' not in result,'Sign-in expired or declined. No cards were sent.')
    ids=result.get('client_id',[client])
    require(len(ids)==1 and ids[0] and ids[0]!=NEW and (not client or client==ids[0]))
    require(len(result.get('code',[]))==1)
    return ids[0],result['code'][0],uri

def login(host,account):
    nonce=secrets.token_urlsafe(32);verifier=secrets.token_urlsafe(48)
    client,code,uri=callback(secrets.token_urlsafe(32),nonce,verifier,host,account.get('client'))
    data=read(TOKEN,form=dict(grant_type='authorization_code',client_id=client,code=code,
              code_verifier=verifier,redirect_uri=uri,resource=API))
    disc=read(AUTH+'/.well-known/openid-configuration')
    require(disc['issuer']==AUTH and disc['jwks_uri'].startswith(AUTH+'/'))
    c=verify(data['id_token'],client,nonce,read(disc['jwks_uri'])['keys'])
    require(not account or account['sub']==c['sub'],'Wrong account. Select Add account to switch.')
    require(GRANT in data.get('scope','').split(),'ChatGPT plan use was not granted.')
    return Session(dict(client=client,sub=c['sub'],label=c.get('email') or 'ChatGPT'),data,disc)

def stream(lines):
    chunks=[]
    for line in lines:
        if not line.startswith(b'data:'):continue
        raw=line[5:].strip()
        if raw==b'[DONE]':break
        event=json.loads(raw);typ=event.get('type')
        if typ=='response.output_text.delta':chunks.append(event['delta'])
        if typ=='response.completed':
            answer=''.join(chunks) or ''.join(part['text'] for item in event['response']['output']
                for part in item.get('content',[]) if part.get('type')=='output_text')
            try:return json.loads(answer)
            except ValueError:raise Problem('The model did not return usable JSON. Nothing changed.') from None
        if typ in ('response.failed','error','response.incomplete'):
            if b'subscription_sharing_usage' in raw:raise Problem('ChatGPT plan usage unavailable or exhausted. Check Manage usage.')
            raise Problem('Response failed or incomplete. Nothing changed.')
    raise Problem('Stream interrupted. No partial result was used.')

def renew(client, token):
    return read(TOKEN,form=dict(grant_type="refresh_token",client_id=client,
                refresh_token=token,resource=API))


def resume(account, store):
    with store.locked():
        token = store.read()
        if not token:
            return None
        disc = read(AUTH+'/.well-known/openid-configuration')
        require(disc["issuer"] == AUTH)
        try:
            data = renew(account["client"], token)
        except Reconnect:
            store.clear()
            return None
        data.setdefault("refresh_token", token)
        require(GRANT in data.get("scope",GRANT).split())
        store.write(data["refresh_token"])
    # Persist rotation before model discovery, which may fail independently.
    session = Session(account, data, disc)
    session.store = store
    return session


class Session:
    def __init__(self,account,data,disc):
        self.account=account;self.disc=disc;self.store=None;self.lock=threading.Lock()
        self.models=[];self.refresh=None;self.update(data)
        self.models=[(m['display_name'],m['slug']) for m in read(API+'/models',token=self.access)['models'] if m.get('visibility')=='list']
        require(self.models,'No eligible models returned for this account.')
    def update(self,data):
        require(GRANT in data.get('scope',GRANT).split())
        self.access=data['access_token'];self.refresh=data.get('refresh_token',self.refresh)
        self.expires=time.monotonic()+float(data.get('expires_in',3600))
    def send(self,body):
        with self.lock:
            require(self.access,'Sign in again.')
            if time.monotonic()+90>=self.expires:
                require(self.refresh,'Sign in again.')
                if self.store:
                    with self.store.locked():
                        if self.store.read() != self.refresh:
                            raise Reconnect("Saved session changed. Reopen Workbench.")
                        self.update(renew(self.account["client"], self.refresh))
                        self.store.write(self.refresh)
                else:
                    self.update(renew(self.account["client"], self.refresh))
            with fetch(API+'/responses',token=self.access,body=body) as r:return stream(r)
    def remember(self, store):
        if not self.refresh:
            return False
        with store.locked():
            store.write(self.refresh)
        self.store = store
        return True

    def end(self):
        try:
            return self._revoke()
        finally:
            if self.store:
                with self.store.locked():
                    self.store.clear()

    def _revoke(self):
        with self.lock:
            token=self.refresh;self.refresh=self.access=None
            if not token:return True
            for wait in (0,1):
                time.sleep(wait)
                try:
                    with fetch(self.disc['revocation_endpoint'],form=dict(token=token,token_type_hint='refresh_token',
                            client_id=self.account['client'])) as r:
                        if r.status==200:return True
                except Exception:pass
            return False
