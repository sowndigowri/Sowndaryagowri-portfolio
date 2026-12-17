import json,shutil,os
h=open('frontend/index.html',encoding='utf-8').read()
d=json.load(open('knowledge/content.json',encoding='utf-8'))
def sub(a,b):
    global h; assert a in h,a; h=h.replace(a,b)
sub('<title>Sowndaryagowri N | AI & Data Science</title>','<title>Sowndaryagowri N | AI & Data Science</title><meta name="claude:search" content="Personal portfolio of Sowndaryagowri N, an AI and Data Science graduate. It shows skills, projects, internship, research, education and certifications, with a question box. Dark navy design with cyan accents.">')
sub("fetch('api/content').then(r=>r.json()).then(d=>{","const DATA="+json.dumps(d).replace('</','<\\/')+";\nPromise.resolve(DATA).then(d=>{")
a=h.index(" try{const r=await fetch('api/chat'"); b=h.index("$('#send').onclick")
h=h[:a]+''' const d=find(q);if(g!==generation)return;w.className='';w.textContent=d;
 if($('#voice').checked&&window.speechSynthesis){speechSynthesis.cancel();speechSynthesis.speak(new SpeechSynthesisUtterance(d))}}
function find(q){
 const stop=new Set('who what is are was the a an of her she tell me about explain does did do have has to in on for and where'.split(' '));
 const words=s=>(s.toLowerCase().match(/[a-z]+/g)||[]).filter(w=>!stop.has(w)&&w.length>1).map(w=>w.slice(0,5));
 const want=words(q);let best=null,top=0;
 if(/who is/i.test(q)&&/sownd/i.test(q))return DATA.sections[0].items[0].text;
 for(const s of DATA.sections)for(const i of s.items){
  const head=words(i.title+' '+s.title),body=words([i.text,i.mine,i.tech,i.kind].join(' '));
  const n=want.reduce((t,w)=>t+(head.includes(w)?3:body.includes(w)?1:0),0);if(n>top){top=n;best=i}}
 if(!best||top<2)return "I don't have verified information about that. Try asking about her skills, projects, internship or research.";
 if(/contribut|her role/i.test(q)&&best.key)return best.title+' ('+best.kind+'): '+(best.mine||'her contribution is not specified yet.');
 return best.title+': '+best.text}
'''+h[b:]
os.makedirs('docs/assets',exist_ok=True)
shutil.copy('frontend/assets/resume.pdf','docs/assets/resume.pdf')
open('docs/index.html','w',encoding='utf-8').write(h)
open('docs/.nojekyll','w').close()
