(async()=>{
const base='https://chakrirpathshala.pages.dev/tp/';
eval(await (await fetch(base+'h.js?v='+Date.now())).text());
eval((await (await fetch(base+'cv.js?v='+Date.now())).text()).replace('if(have.some','if(false&&have.some'));
window.__M=await (await fetch(base+(window.__S||'Math').toLowerCase()+'.json?v='+Date.now())).json();
const sl=ms=>new Promise(r=>setTimeout(r,ms));
window.__waitBtn=async(t)=>{for(let i=0;i<80;i++){if([...document.querySelectorAll('button')].some(b=>b.innerText.trim()===t))return true;await sl(500)}return false};
window.__step1=async(t)=>{await __waitBtn('Duplicate Service');await sl(1500);const r=await __dup(__M[t].title);const o=await __openFile();return r+' '+o+' N'+(location.href.match(/id=(\d+)/)||[])[1]};
window.__step2=async(t)=>await __addContent()+' '+await __fill(__M[t].short,__M[t].html)+' '+__check();
window.__delOld=async()=>{const im=document.querySelector('img[alt^="cover-image"]');if(!im)return 'noold';let c=im.parentElement,b=null;for(let i=0;i<4&&!b;i++){b=[...c.querySelectorAll('button')].find(x=>!x.innerText.trim());c=c.parentElement}if(!b)return 'nobtn';b.click();await sl(1200);const y=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()==='Yes');y&&y.click();await sl(3000);return 'deleted'};
window.__covers=(t)=>{window.__r='run';(async()=>{const a=await __cv(window.__S||'Math',t);await sl(1500);const d=await __delOld();return a+' '+d+' :: '+[...document.querySelectorAll('img')].filter(i=>/cover|_c\.jpg|_t\.jpg/.test(i.alt)).map(i=>i.alt).join(',')})().then(r=>window.__r=r).catch(e=>window.__r='ERR '+e.message);return 'started'};
const setv=(inp,v)=>{Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(inp,v);inp.dispatchEvent(new Event('input',{bubbles:true}));inp.dispatchEvent(new Event('blur',{bubbles:true}))};
window.__setTitle=async(t)=>{const i=document.querySelector('input[placeholder="Name of Service"]');setv(i,__M[t].title);await sl(500);return 'title'};
window.__yesDel=async()=>{const y=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Yes, Delete');if(!y)return 'noyes';y.click();await sl(2500);return 'deleted'};
window.__upd=async(t)=>{await __setTitle(t);const r=await __fill(__M[t].short,__M[t].html);return r+' '+__check()};
window.__delOld=async()=>{const ims=[...document.querySelectorAll('img')].filter(i=>/cover-image|_(all|free|p\d)_c\.jpg/.test(i.alt));if(ims.length<2)return 'one';const im=ims[0];let c=im.parentElement,b=null;for(let i=0;i<4&&!b;i++){b=[...c.querySelectorAll('button')].find(x=>!x.innerText.trim());c=c.parentElement}if(!b)return 'nobtn';b.click();await sl(1200);const y=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()==='Yes');y&&y.click();await sl(3000);return 'deleted'};
window.__mx=1;
})();
