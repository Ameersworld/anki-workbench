import sys,csv,zipfile,pathlib,html,json
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent / 'addon'))
import core
n=0
for row in [
 ('<p>What is 2 &lt; 3?</p>', '<details><summary>Trace</summary><pre>a &amp; b<br>c</pre></details>'),
 ('<div>Unicode Δ</div>', '<p>first</p><p>first</p><p>&#39;test&#39;</p>'),
]:
 for raw in row[:2]:
  for block in core.blocks(raw):
   i,j=core.span(raw,block,'')
   assert html.unescape(raw[i:j])==block[2]
   x=core.patch(raw,i,j,'a<b & c')
   assert x==raw[:i]+'a&lt;b &amp; c'+raw[j:]
   n+=1
print('blocks',n)
raw='<p>foo &amp; x &gt; y</p>'
a,b=core.span(raw,core.blocks(raw)[0],'x > y')
assert raw[a:b]=='x &gt; y'
r={k:'one' for k in core.keys};r['walkthrough']='A second step';r['solution']='echo "a"\n\tfoo'
assert len(core.export(core.validate('generate',{'cards':[r]},1)).splitlines()[-1].split('\t'))==3
assert json.loads(core.payload('revise',core.MINIS[0],{}))['store']==False
for fn in [lambda:core.span('foo foo',(0,7,'foo foo'),'foo'),lambda:core.validate('generate',{'cards':[r,r]},2),lambda:core.validate('revise',{'candidates':[{}]},3)]:
 try:fn()
 except ValueError:continue
 raise Exception
import plan, time, io
from unittest.mock import patch
from cryptography.hazmat.primitives.asymmetric import rsa,padding
from cryptography.hazmat.primitives import hashes
from urllib.parse import urlsplit,parse_qs,urlencode
from urllib.request import urlopen
from threading import Thread
key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
jwk=dict(kid='fixture',kty='RSA',n=plan.b64(key.public_key().public_numbers().n.to_bytes(256,'big')),e='AQAB')
def js(x):return plan.b64(json.dumps(x).encode())
def token(**claims):
 payload=dict(iss=plan.AUTH,sub='demo',aud='alpha',nonce='n',exp=time.time()+900)
 payload.update(claims)
 msg=js(dict(alg='RS256',kid='fixture'))+'.'+js(payload)
 return msg+'.'+plan.b64(key.sign(msg.encode(),padding.PKCS1v15(),hashes.SHA256()))
def fail(fn):
 try:fn()
 except plan.Problem:return
 raise AssertionError
assert plan.verify(token(),'alpha','n',[jwk])['sub']=='demo'
for invalid in (dict(nonce='wrong'),dict(aud='wrong'),dict(iss='wrong'),dict(exp=0)):
 fail(lambda:plan.verify(token(**invalid),'alpha','n',[jwk]))
fail(lambda:plan.verify(token(),'alpha','n',[dict(jwk,n=plan.b64(bytes([255])*256))]))
def fake_browser(uri):
 q=parse_qs(urlsplit(uri).query)
 def callback():
  with urlopen(q['redirect_uri'][0]+'?'+urlencode(dict(state=q['state'][0],code='fake',client_id='alpha')),timeout=5) as f:assert f.status==200
 Thread(target=callback,daemon=True).start()
 return True
with patch.object(plan.webbrowser,'open',fake_browser):
 assert plan.callback('state','n','v','host',None)[0]=='alpha'
 fail(lambda:plan.callback('state','n','v','host','other'))
def fake(endpoint,**kw):
 if endpoint==plan.TOKEN:return dict(scope=plan.GRANT,id_token=token(),access_token='test',refresh_token='refresh')
 if endpoint.endswith('openid-configuration'):return dict(issuer=plan.AUTH,jwks_uri=plan.AUTH+'/keys',revocation_endpoint=plan.AUTH+'/revoke')
 if endpoint.endswith('/keys'):return dict(keys=[jwk])
 if endpoint.endswith('/models'):return dict(models=[dict(display_name='Example',slug='demo',visibility='list'),dict(visibility='hide')])
 raise Exception
def event(t,**kw):return b'data: '+json.dumps(dict(type='response.'+t,**kw)).encode()+b'\n\n'
sample=event('output_text.delta',delta='{"ok":true}')+event('completed')
with patch.object(plan,'read',fake), patch.object(plan.secrets,'token_urlsafe',return_value='n'),patch.object(plan,'callback',return_value=('alpha','test','uri')):
 sess=plan.login('host',{})
 assert sess.models==[('Example','demo')]
 fail(lambda:plan.login('host',{'sub':'other'}))
 sess.expires=0
 with patch.object(plan,'fetch',return_value=io.BytesIO(sample)):assert sess.send('{}')['ok']
for t in ['incomplete','failed','error']:fail(lambda:plan.stream(io.BytesIO(event(t))))
fail(lambda:plan.stream(io.BytesIO(sample.split(b'\n')[:1][0])))
def deny(ep,**kw):
 obj=fake(ep,**kw)
 if ep==plan.TOKEN:obj['scope']='openid'
 return obj
with patch.object(plan,'read',deny),patch.object(plan.secrets,'token_urlsafe',return_value='n'),patch.object(plan,'callback',return_value=('alpha','test','uri')):
 fail(lambda:plan.login('host',{}))
print('Signatures, callback, grant, identity, catalog, simulated refresh and streaming checks passed')

import teaching
from build import public
assert all((pathlib.Path("addon") / name).is_file() for name in public)
for goal, task in [
    ("recall", "Produce everyday Spanish greetings"),
    ("explain", "Explain why successive percentage changes differ"),
    ("apply", "Scale a recipe"),
    ("interpret", "Interpret a historical source"),
    ("auto", "Learn musical intervals"),
]:
    ctx = dict(request=task, count=1, goal=goal, source="EXCERPT", example="STYLE")
    body = json.loads(core.payload("generate",core.MINIS[0], ctx))
    instructions = body["instructions"]
    assert json.loads(body["input"][0]["content"]) == ctx
    assert "EXCERPT" not in instructions and "STYLE" not in instructions
    assert "DevOps" not in instructions and "name: author" in instructions
    for key in ("recall","apply","explain","interpret"):
        example = (teaching.ROOT / "author" / (key + ".md")).read_text(encoding="utf8")
        assert (example in instructions) == (goal in ("auto", key))
assert "name: author" not in teaching.instructions("revise")
assert "name: revise" in teaching.instructions("revise")
assert "Self-check" in core.export([r])
assert "A second step" in core.export([r])
for data in ({"cards":[dict(r,walkthrough=r["essence"])]}, {"needs_context":"Please supply the poem."}):
    try:
        core.validate("generate", data, 1)
    except ValueError:
        continue
    raise AssertionError("Rejected output was accepted")
print("Skill routing, source separation, export and quality checks passed")

models = [('Other','other'), ('Astra',core.ASTRA)]
assert core.preference(models,'generate',{}) == (core.ASTRA,'low')
assert core.preference(models,'revise',{}) == (core.ASTRA,'low')
assert core.preference(models[:1],'generate',{'model':core.ASTRA,'effort':'low'}) == (None,None)
assert core.preference(models,'generate',{'model':'other','effort':'high'}) == (core.ASTRA,'low')
assert json.loads(core.payload('generate',core.ASTRA,{},'low'))['reasoning']=={'effort':'low'}
assert 'reasoning' not in json.loads(core.payload('revise',core.MINIS[0],{}))
minimal=dict(r,check='',followup='',answer='')
assert core.export(core.validate('generate',{'cards':[minimal]},1)).count('<details>')==1
for invalid in [lambda:core.payload('generate',core.ASTRA,{},'medium'),
                lambda:core.payload('generate',core.MINIS[0],{},'low'),
                lambda:core.validate('generate',{'cards':[dict(minimal,followup='Why?')]},1),
                lambda:core.validate('revise',{'candidates':[dict(approach='x',replacement='y',check='')]},3)]:
    try:invalid()
    except ValueError:continue
    raise AssertionError('Invalid request or result accepted')
print('Model preference, reasoning and optional folds passed')

snapshot = {"Front":"unrelated question", "Back":"selected block<br>private detail"}
for profile, limit in [('economy', 1), ('balanced', 3), ('quality', 5)]:
    context = core.revision_context('clarify','Back','selected','selected block',snapshot,profile)
    body = core.payload('revise',core.MINIS[0],context,profile=profile)
    prompt = core.manual_prompt(body)
    assert ('private detail' in prompt) == (profile != 'economy')
    assert ('unrelated question' in prompt) == (profile != 'economy')
    assert 'selected block' in prompt and f'at most {limit} candidate' in prompt
    assert teaching.PROFILES[profile][2] == limit
    rows = [dict(approach='a',replacement=str(i),check='ok') for i in range(limit+1)]
    reply = json.dumps({'candidates':rows[:-1]})
    assert core.validate('revise',core.parse_paste('```json\n'+reply+'\n```'),limit)==rows[:-1]
    try:core.validate('revise',{'candidates':rows},limit)
    except ValueError:pass
    else:raise AssertionError('Candidate limit bypassed')
assert core.preference(models+[('Mini','gpt-5-mini')],'generate',{},'economy')==('gpt-5-mini',None)
assert core.preference(models,'revise',{},'quality')==(core.ASTRA,'low')
assert core.preference(models[:1],'generate',{},'quality')==(None,None)
assert len(teaching.guidance('generate','auto','economy'))<len(teaching.guidance('generate','auto','balanced'))
assert '£100' in teaching.guidance('generate','explain','economy')
assert core.validate('generate',core.parse_paste(json.dumps({'cards':[minimal]})),1)==[minimal]
try:core.parse_paste('incomplete')
except ValueError:pass
else:raise AssertionError('Invalid reply accepted')
print('Manual transfer, privacy boundaries and usage profiles passed')

for profile in teaching.PROFILES:
 for mode in ('generate','revise'):
  assert core.preference(models,mode,{'model':core.ASTRA,'effort':'max'},profile)==(core.ASTRA,'low')
  assert core.preference([('Unknown','future-mini'),('Mini','gpt-5-mini')],mode,{},profile)==('gpt-5-mini',None)
  assert core.preference([],mode,{},profile)==(None,None)
  assert json.loads(core.payload(mode,core.ASTRA,{}))['reasoning']=={'effort':'low'}

assert core.picker_models(models)==[models[0],("GPT-6.3 Astra Light","gpt-6.3-astra")]
assert json.loads(core.payload("generate","other",{}))["model"]=="other"
for slug in ("gpt-6-astra","gpt-6.1-astra","gpt-6.2-astra","future-mini"):
 assert core.preference([("Other",slug)],"generate",{"model":slug})==(None,None)
 assert core.preference([("Other",slug),("Mini","gpt-5-mini")],"generate",{})==("gpt-5-mini",None)
for mode in ("generate","revise"):
 for profile in teaching.PROFILES:
  body=json.loads(core.payload(mode,core.ASTRA,{},profile=profile))
  assert (body["model"],body["reasoning"])==("gpt-6.3-astra",{"effort":"low"})
  for slug,effort in [(core.ASTRA,e) for e in ("medium","high","xhigh","max","auto")]:
   try:core.payload(mode,slug,{},effort,profile)
   except ValueError:pass
   else:raise AssertionError((slug,effort))
assert core.manual_prompt(core.payload("generate",None,{}))
print("GPT-6.3 Astra Light automatic selection and mini fallback passed")

# A blank line must survive JSON, preview data and HTML export on one TSV row.
paragraphs = ["The filename locates the file.", "The descriptor keeps it open.",
              "Check open files with lsof +L1."]
worked = dict(r, walkthrough="\n\n".join(paragraphs))
parsed = core.parse_paste(json.dumps({"cards": [worked]}))
rows = core.validate("generate", parsed, 1)
assert rows[0]["walkthrough"] == worked["walkthrough"]
exported = core.export(rows)
assert "<br><br>".join(paragraphs) in exported
assert len([line for line in exported.splitlines() if not line.startswith("#")]) == 1
raw = "<b>Keep</b>Selected<i>Also keep</i>"
assert core.patch(raw, raw.index("Selected"), raw.index("<i>"), worked["walkthrough"]) == (
    "<b>Keep</b>" + "<br><br>".join(paragraphs) + "<i>Also keep</i>")
print("Walkthrough paragraph breaks passed")

# Qt counts UTF-16 units. The second copy must be the only changed range.
snapshot = {"Front":"<b>🔎 same &amp; same</b><br>Next", "Back":"<p>Keep me</p>"}
doc, spans = core.passage_view(snapshot)
start = core.qt_length(doc[:doc.rindex("same")])
name, _, i, j = core.passage_selection(snapshot, spans, start, start+4, "same")
assert core.patch(snapshot[name],i,j,"updated")=="<b>🔎 same &amp; updated</b><br>Next"
for x,y in ((start,start),(start,start+12),(0,5)):
 try:core.passage_selection(snapshot,spans,x,y,"same")
 except ValueError:pass
 else:raise AssertionError("Invalid target accepted")

from types import SimpleNamespace as NS
from unittest.mock import Mock
class BasicNote(dict):
 def fields_check(self):
  return int("Duplicate" in self["Front"])
collection=Mock()
collection.decks.all_names_and_ids.return_value=[NS(id=42)]
collection.models.by_name.return_value={"flds":[{"name":"Front"},{"name":"Back"}],"tmpls":[{}]}
collection.new_note.side_effect=lambda model:BasicNote()
for did,items in [(43,[worked]),(42,[worked,dict(worked,front="Duplicate")])]:
 try:core.add_batch(collection,did,items,NS)
 except ValueError:pass
 else:raise AssertionError("Invalid batch accepted")
collection.add_notes.assert_not_called()
assert core.add_batch(collection,42,[worked],NS)==1
request=collection.add_notes.call_args.args[0][0]
assert request.deck_id==42 and request.note.tags==["pattern::"+worked["pattern"]]
assert request.note["Back"]==exported.splitlines()[-1].split("\t")[1]
print("Deck insertion, duplicate guard, HTML fidelity and exact highlighted ranges passed")

from contextlib import nullcontext
import vault
class FakeStore:
 value=None
 def locked(self):return nullcontext(self)
 def read(self):return self.value
 def write(self,value):self.value=value
 def clear(self):self.value=None
store=FakeStore()
assert sess.remember(store) and store.value=="refresh"
account=sess.account
assert vault.Keychain("profile1",account).key!=vault.Keychain("profile2",account).key
with patch.object(plan,"read",fake),patch.object(plan,"renew",return_value=dict(access_token="abc",refresh_token="next")):
 restored=plan.resume(account,store)
 assert store.value==restored.refresh=="next"
 with patch.object(plan,"fetch",return_value=nullcontext(NS(status=200))):
  assert restored.end() and not store.value
store.value="old"
with patch.object(plan,"read",fake),patch.object(plan,"renew",side_effect=plan.Problem("offline")):
 fail(lambda:plan.resume(account,store))
 assert store.value=="old"
with patch.object(plan,"read",fake),patch.object(plan,"renew",side_effect=plan.Reconnect("expired")):
 assert plan.resume(account,store) is None and store.value is None
print("Simulated profile isolation, renewal, rotation, offline retry and logout passed")

# The core comparison travels with every draft, including Economy on Automatic.
for profile in teaching.PROFILES:
    for goal in teaching.GOALS:
        instructions = json.loads(core.payload('generate', core.ASTRA, {'goal':goal}, profile=profile))['instructions']
        assert instructions.count("How do you find the median?") == 1
        assert "Four rents" in instructions and "Skip checks" in instructions
        assert "Docker publishes" not in instructions
    assert "Four rents" not in teaching.guidance("revise", "auto", profile)
print("Question design examples verified across all profiles and goals")
