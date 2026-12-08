(async()=>{
const sl=ms=>new Promise(r=>setTimeout(r,ms));
if(!window.__patched){const oc=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){if(!this.isConnected){this.style.display='none';document.body.appendChild(this)}return}return oc.call(this)};window.__patched=1}
const setv=(inp,v)=>{Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(inp,v);inp.dispatchEvent(new Event('input',{bubbles:true}));inp.dispatchEvent(new Event('blur',{bubbles:true}))};
const btn=t=>[...document.querySelectorAll('button')].find(b=>b.innerText.trim()===t);
window.__sl=sl;window.__setv=setv;window.__btn=btn;
window.__dup=async(title)=>{const src=location.search;btn('Duplicate Service').click();await sl(1200);setv(document.querySelector('input[placeholder="Enter service title"]'),title);await sl(300);btn('Duplicate').click();for(let i=0;i<30;i++){await sl(500);if(location.search!==src)break}await sl(2000);const nn=btn('Not now');if(nn)nn.click();await sl(500);return 'dup'};
window.__openFile=async()=>{const b=btn('Add file or link');b.scrollIntoView();for(const t of ['pointerdown','mousedown','pointerup','mouseup','click'])b.dispatchEvent(new PointerEvent(t,{bubbles:true,button:0,pointerType:'mouse'}));await sl(700);const mi=[...document.querySelectorAll('[role=menuitem]')].find(e=>e.innerText.includes('Computer File'));if(!mi)return 'nomenu';mi.click();await sl(1200);return 'open'};
window.__addContent=async()=>{for(let i=0;i<60;i++){const b=[...document.querySelectorAll('[role=dialog] button')].find(b=>b.innerText.trim()==='Add content');if(b&&!b.disabled&&!b.innerText.includes('loading')){b.click();await sl(2500);return 'added'}await sl(700)}return 'timeout'};
window.__fill=async(short,html)=>{const ed=document.querySelector('.ql-editor');ed.focus();ed.innerHTML=html;await sl(2500);btn('Save').click();await sl(3000);setv(document.querySelector('input[placeholder="This will be visible below your service title"]'),short);await sl(800);btn('Save').click();await sl(3000);return 'filled'};
window.__check=()=>[...document.querySelectorAll('main input')].map(i=>i.value).filter(Boolean).join(' || ')+' ## '+document.querySelector('.ql-editor').innerText.slice(0,70)+' ## '+document.querySelector('main').innerText.match(/ChakrirPathshala_[^\n]*/g);
window.__setPrice=async(p)=>{const lab=[...document.querySelectorAll('main label, main div, main p, main span')].find(e=>e.innerText&&e.innerText.trim()==='Price');let i=null;if(lab){let c=lab.parentElement;for(let k=0;k<3&&c;k++){i=c.querySelector('input');if(i)break;c=c.parentElement}}if(!i)return 'noprice';setv(i,String(p));await sl(500);return 'price='+i.value};
window.__setTitle=async(t)=>{const i=document.querySelector('main input');setv(i,t);await sl(300);return 'title'};
window.__next=async(nk,nt)=>{const y=__P[nk][nt];const a=location.search;const r=await __dup(y.title);if(location.search===a)return 'DUPFAIL';return r+' '+(location.search.match(/id=\d+/)||'')+' '+await __openFile()};
window.__step=async(k,t,nk,nt)=>{const x=__P[k][t];let r=await __addContent();r+=' '+await __setPrice(x.price);r+=' '+await __fill(x.short,x.html)+' || '+__check();if(nk){r+=' ## NEXT '+await __next(nk,nt)}return r};
const rr=await fetch('https://chakrirpathshala.pages.dev/tp/b.json?'+Date.now());window.__P=await rr.json();
const B={Computer:'কম্পিউটার',Environment:'পরিবেশ',ArtCulture:'শিল্প ও সংস্কৃতি',StaticGK:'স্ট্যাটিক জিকে',History:'ইতিহাস',Geography:'ভূগোল',Polity:'সংবিধান',Economy:'অর্থনীতি',Science:'বিজ্ঞান',WestBengal:'পশ্চিমবঙ্গ'};for(const k in __P){__P[k].all.title=`🔥 ব্রহ্মাস্ত্র · ${B[k]} — সম্পূর্ণ সেট (পার্ট ১–৫, ৫০০০ প্রশ্ন + নোট + PYQ)`};
window.__fixdesc=async(k,t)=>{await sl(2500);const nn=btn('Not now');if(nn)nn.click();const ed=document.querySelector('.ql-editor');ed.focus();ed.innerHTML=__P[k][t].html;await sl(2500);btn('Save').click();await sl(3500);return k+' '+t+' saved'};
window.__ready=1;
})();
