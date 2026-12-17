import re,json,html,urllib.request,urllib.error
from html.parser import HTMLParser
if __package__:
 from . import teaching
else:
 import teaching
class Parts(HTMLParser):
 def __init__(self,raw):
  super().__init__(convert_charrefs=False)
  self.raw=raw; self.rows=[]; self.hide=0
  self.starts=[0]+[m.end() for m in re.finditer('\n',raw)]
  self.feed(raw); self.close()
 def handle_starttag(self,t,a):
  if t in ('script','style','textarea','title'):self.hide+=1
 def handle_endtag(self,t):
  if t in ('script','style','textarea','title'):self.hide=max(0,self.hide-1)
 def handle_data(self,data):
  if self.hide:return
  line,col=self.getpos(); i=self.starts[line-1]+col
  if self.rows and self.rows[-1][1]==i:self.rows[-1]=(self.rows[-1][0],i+len(data))
  else:self.rows.append((i,i+len(data)))
 def handle_entityref(self,x):self.handle_data('&'+x+';')
 def handle_charref(self,x):self.handle_data('&#'+x+';')
def blocks(raw):
 return [(a,b,html.unescape(raw[a:b])) for a,b in Parts(raw).rows if raw[a:b].strip()]
def span(raw,block,selected):
 a,b,full=block
 if not selected or selected==full:return a,b
 if full.count(selected)!=1:raise ValueError('Select a unique phrase or the entire block.')
 start=full.index(selected);bounds={0:a};pos=0
 for m in re.finditer(r'&(?:#\d+|#x[\da-fA-F]+|\w+);|[\s\S]',raw[a:b]):
  pos+=len(html.unescape(m.group()));bounds[pos]=a+m.end()
 if html.unescape(raw[a:b])!=full or start not in bounds or start+len(selected) not in bounds:raise ValueError('Select the full block instead.')
 i,j=bounds[start],bounds[start+len(selected)]
 if html.unescape(raw[i:j])!=selected:raise ValueError('Ambiguous HTML selection.')
 return i,j
def patch(raw,i,j,replacement):
 if not replacement.strip() or not 0<=i<j<=len(raw):raise ValueError('Invalid selection.')
 return raw[:i]+html.escape(replacement).replace('\n','<br>')+raw[j:]
keys='front evidence essence solution walkthrough check followup answer pattern'.split()
def validate(mode,obj,count):
 if not isinstance(obj,dict):raise ValueError('Expected an object.')
 if mode=='generate' and isinstance(obj.get('needs_context'),str):
  raise ValueError('More context needed — '+obj['needs_context'][:300])
 rows=obj.get('cards' if mode=='generate' else 'candidates')
 if not isinstance(rows,list) or not 1<=len(rows)<=count:raise ValueError('No usable result or too many items. Narrow the request.')
 if mode=='generate' and len(rows)!=count:raise ValueError('Incomplete batch. Try a smaller count.')
 seen=set()
 for r in rows:
  fields=keys if mode=='generate' else ['approach','replacement','check']
  optional = {'evidence','solution','check','followup','answer'} if mode=='generate' else set()
  if not isinstance(r,dict) or set(r)!=set(fields) or any(
      not isinstance(r[k],str) or (not r[k].strip() and k not in optional) for k in fields):
   raise ValueError('Incomplete response. Nothing changed.')
  if mode=='generate' and bool(r['followup'].strip()) != bool(r['answer'].strip()):
   raise ValueError('A follow-up needs both a question and an answer.')
  ident=r.get('front',r.get('replacement')).strip().casefold()
  if ident in seen:raise ValueError('Duplicate result. Nothing changed.')
  if mode=='generate' and r['essence'].strip().casefold()==r['walkthrough'].strip().casefold():
   raise ValueError('The walkthrough repeats the essence. Request a worked example.')
  seen.add(ident)
  if mode=='generate' and not re.fullmatch('[a-z0-9-]{1,70}',r['pattern']):raise ValueError('Invalid pattern tag.')
 return rows
def export(rows):
 def fmt(t):return html.escape(t).replace('\t','    ').replace('\r','').replace('\n','<br>')
 def code(t):return '<pre style="white-space:pre-wrap">'+fmt(t)+'</pre>' if t else ''
 lines=['#separator:Tab','#html:true','#notetype:Basic','#tags column:3','#columns:Front\tBack\tTags']
 for r in rows:
  f='<div style="text-align:left">'+fmt(r['front'])+code(r['evidence'])+'</div>'
  b='<div style="text-align:left"><b>Essence</b><p>'+fmt(r['essence'])+'</p>'+code(r['solution'])
  for h,t in [('Worked walkthrough',r['walkthrough']),('Self-check',r['check']),(r['followup'],r['answer'])]:
   if not t.strip():continue
   b+='<details><summary>'+fmt(h)+'</summary><p>'+fmt(t)+'</p></details>'
  lines.append('\t'.join([f,b+'</div>','pattern::'+r['pattern']]))
 return '\n'.join(lines)+'\n'

ASTRA = "gpt-6.3-astra"
# Explicit preferences only. Catalogue order does not indicate capability.
MINIS = ("gpt-5.4-mini", "gpt-5-mini", "gpt-4.1-mini")


def supported_models(models):
    return [("GPT-6.3 Astra Light" if slug == ASTRA else name, slug)
            for name, slug in models if slug in (ASTRA,) + MINIS]


def preference(models, mode, saved, profile="balanced"):
    available = {slug for _, slug in models}
    order = MINIS + (ASTRA,) if profile == "economy" else (ASTRA,) + MINIS
    selected = saved.get("model")
    if selected not in order or selected not in available:
        selected = next((slug for slug in order if slug in available), None)
    return selected, "low" if selected == ASTRA else None


def payload(mode, model, context, effort=None, profile="balanced"):
    # Manual prompt preparation has no model and makes no network request.
    if model is not None and model not in (ASTRA,) + MINIS:
        raise ValueError("Model outside the GPT-6.3 Astra Light and mini selection")
    data = dict(model=model, store=False, stream=True,
                instructions=teaching.guidance(mode, context.get("goal", "auto"), profile),
                input=[dict(role="user", content=json.dumps(context, ensure_ascii=False))])
    if model == ASTRA:
        if effort not in (None, "low"):
            raise ValueError("Only GPT-6.3 Astra Light is supported for Astra requests")
        effort = "low"
    if effort:
        if model != ASTRA:
            raise ValueError("Unsupported reasoning setting")
        data["reasoning"] = {"effort": effort}
    return json.dumps(data, ensure_ascii=False, indent=2)


def manual_prompt(body):
    data = json.loads(body)
    return data["instructions"] + "\n\nTask data (JSON)\n" + data["input"][0]["content"]


def parse_paste(raw):
    raw = raw.strip()
    if len(raw) > 500000:
        raise ValueError("Reply is too large.")
    if raw.startswith(("```json\n", "```\n")) and raw.endswith("```"):
        raw = raw.split("\n", 1)[1][:-3]
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        raise ValueError("Paste only the complete JSON reply.") from None


def revision_context(request, field, selected, block, snapshot, profile):
    context = dict(request=request, field=field, selected=selected, block=block)
    if profile != "economy":
        context["note"] = {
            name: "\n".join(part[2] for part in blocks(raw))
            for name, raw in snapshot.items()
        }
    return context
