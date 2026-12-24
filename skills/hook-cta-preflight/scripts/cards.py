"""Render private, offline comprehension cards to stdout. No audience tracking."""
import argparse
import json
import sys
from pathlib import Path

from preflight import evaluate

TEMPLATE = """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Private message test</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#102e36;color:#faf7ed;font:18px/1.5 system-ui,sans-serif;display:grid;place-items:center;min-height:100svh}
main{width:min(42rem,91vw);padding:clamp(1.1rem,4vw,2.7rem) 0}small{letter-spacing:.13em;text-transform:uppercase;color:#b1dfd3;font-size:.77rem;font-weight:700}
h1{font-size:clamp(1.85rem,5.7vw,3.1rem);line-height:1.14;letter-spacing:-.03em;margin:.75em 0;text-wrap:pretty}
p{color:#d2e3df;max-width:36em}button{font:inherit;font-weight:700;cursor:pointer;padding:.72em 1em;margin:.4em .5em .3em 0;border:0;border-radius:.55em;background:#d8f285;color:#102e36}
button:focus-visible{outline:3px solid white;outline-offset:4px}button.alt{background:#254e56;color:white}
</style>
<main><small>Private preview · No sign-up</small><section aria-live="polite" id="view"></section><nav id="actions"></nav></main>
<script>
const groups=__CARDS__,view=document.querySelector('#view'),nav=document.querySelector('#actions');
function show(title,note=''){
  const h=document.createElement('h1'),p=document.createElement('p');
  h.textContent=title;p.textContent=note;view.replaceChildren(h,p);nav.replaceChildren();
}
function button(label,fn,alt=false){
  const b=document.createElement('button');b.textContent=label;b.onclick=fn;b.className=alt?'alt':'';nav.append(b)
}
function choose(){
  show('Choose a private test.','Moderator only. Give each reader a single version. No responses are collected here. These are draft messages, so please take no real action.');
  for(const stage of Object.keys(groups))button(stage==='hook'?'Opening':'Call to action',()=>prepare(stage))
}
function prepare(stage){
  const choices=groups[stage],item=choices[Math.floor(Math.random()*choices.length)],secs=stage==='hook'?3:5;
  show('Ready to read?', 'You’ll see one draft for '+secs+' seconds. You can also read at your own pace. Please answer aloud afterward. Do not send a message or share private details.');
  function start(timed){
    show(item.line);
    if(timed)setTimeout(recall,secs*1000);else button('Finished reading',recall)
  }
  function recall(){
    show(stage==='hook'?'Who was it for? What was happening?':'What would you do next? What would you expect back?',stage==='hook'?'What, if anything, would make you keep watching?':'What, if anything, would stop you?');
    button('After answering, reveal card ID',()=>{show('Card '+item.id,'Moderator only. Record comprehension separately from interest. Keep timed and self-paced sessions separate.');button('Next reader',choose)})
  }
  button('Start timed preview',()=>start(true));button('Read at my pace',()=>start(false),true)
}
choose();
</script></html>"""


def render(brief, ids):
    evaluate(brief)
    require_ids = set(ids)
    groups = {}
    for row in brief["variants"]:
        if row["id"] in require_ids:
            groups.setdefault(row["stage"], []).append({k: row[k] for k in ("id", "line")})
            require_ids.remove(row["id"])
    if require_ids or len(set(ids)) != len(ids) or not ids:
        raise ValueError("Choose distinct known card IDs")
    # Treat all brief content as data, including script tags and line separators.
    data = json.dumps(groups, ensure_ascii=True).replace("<", r"\u003c")
    return TEMPLATE.replace("__CARDS__", data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("ids", nargs="+")
    args = parser.parse_args()
    try:
        page = render(json.loads(args.brief.read_text(encoding="utf-8")), args.ids)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    sys.stdout.buffer.write(page.encode("utf-8"))
