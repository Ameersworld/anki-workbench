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


def picker_models(models):
    return [("GPT-6.3 Astra Light" if slug == ASTRA else name, slug)
            for name, slug in models]


def preference(models, mode, saved, profile="balanced"):
    available = {slug for _, slug in models}
    order = MINIS + (ASTRA,) if profile == "economy" else (ASTRA,) + MINIS
    selected = saved.get("model")
    if selected not in order or selected not in available:
        selected = next((slug for slug in order if slug in available), None)
    return selected, "low" if selected == ASTRA else None


def payload(mode, model, context, effort=None, profile="balanced"):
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


def passage_view(snapshot):
    """Build a plain-text view and map Qt UTF-16 offsets to original HTML runs."""
    parts, spans, pos = [], [], 0
    for field, raw in snapshot.items():
        title = ("\n\n" if parts else "") + "── " + field + " ──\n"
        parts.append(title)
        pos += qt_length(title)
        for block in blocks(raw):
            value = block[2].replace("\r\n", "\n").replace("\r", "\n")
            parts.append(value + "\n\n")
            end = pos + qt_length(value)
            spans.append((pos, end, field, block))
            pos = end + 2
    return "".join(parts), spans


def qt_length(value):
    return len(value.encode("utf-16-le")) // 2


def passage_selection(snapshot, spans, start, end, selected):
    if start == end:
        raise ValueError("Highlight the words you want to revise first.")
    for lo, hi, field, block in spans:
        if lo <= start < end <= hi:
            text = block[2]
            if qt_length(text) != hi - lo:
                raise ValueError("Choose a passage without mixed line endings.")
            prefix = text.encode("utf-16-le")[:2*(start-lo)].decode("utf-16-le")
            if (not selected.strip() or qt_length(selected) != end-start
                    or not text.startswith(prefix+selected)):
                raise ValueError("Selection changed. Highlight the passage again.")
            raw = snapshot[field]
            # Map exact positions, including repeated phrases and HTML entities.
            a,b,_ = block
            offsets = {0:a}
            length = 0
            for match in re.finditer(r'&(?:#\d+|#x[\da-fA-F]+|\w+);|[\s\S]',raw[a:b]):
                length += len(html.unescape(match.group()))
                offsets[length] = a + match.end()
            i,j = offsets.get(len(prefix)),offsets.get(len(prefix)+len(selected))
            if i is None or j is None or html.unescape(raw[i:j]) != selected:
                raise ValueError("Highlight a complete text passage.")
            return field, block, i, j
    raise ValueError("Select within one text block. Leave headings and adjacent paragraphs out.")


def add_batch(col, deck_id, rows, request_type):
    """Validate the entire batch before a single Anki collection operation."""
    if not any(d.id == deck_id for d in col.decks.all_names_and_ids(include_filtered=False)):
        raise ValueError("Choose an existing regular deck.")
    model = col.models.by_name("Basic")
    if (not model or [f["name"] for f in model["flds"]] != ["Front", "Back"]
            or len(model["tmpls"]) != 1 or model["tmpls"][0].get("did")):
        raise ValueError("Use the standard Basic note type or export TXT.")
    batch = []
    for line in export(rows).split("\n")[5:-1]:
        front, back, tag = line.split("\t")
        note = col.new_note(model)
        note["Front"],note["Back"],note.tags = front,back,[tag]
        if note.fields_check() != 0:
            raise ValueError("Existing or invalid front. Nothing added. Check your deck or export TXT.")
        batch.append(request_type(note=note, deck_id=deck_id))
    if not batch or len(batch) != len(rows):
        raise ValueError("Unexpected batch size. Nothing added.")
    col.add_notes(batch)
    return len(batch)
