{
const P=window.TYPING_P;
const $=i=>document.getElementById(i),esc=s=>s.replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),bn=x=>String(x).replace(/\d/g,d=>'০১২৩৪৫৬৭৮৯'[d]);
const load=(k,d)=>{try{return JSON.parse(localStorage.getItem('typ_'+k))??d}catch(e){return d}},save=(k,v)=>{try{localStorage.setItem('typ_'+k,JSON.stringify(v))}catch(e){}};
const dayNo=()=>{const n=new Date();return Math.max(0,Math.round((Date.UTC(n.getFullYear(),n.getMonth(),n.getDate())-Date.UTC(2026,11,10))/864e5))};
const dayDate=n=>new Date(2026,11,10+n).toLocaleDateString('bn-IN',{day:'numeric',month:'long',year:'numeric'});
const W='a all and any are as ask at back be bed book but by call can come day did do each end fall far find first for from gas get give glad go good had half hand has have he help her his home how if in into is it just keep know lad large last less let life like line list long look made make man many may me men more most much must name near need new next no not now of off old on one only or other our out over own page part place point pull put quick quit read right road room run sad said salad same see sell set shall she should side small so some state still such take talk tell than that the their them then there they thing think this time to too top try two under up use very wait want was water way we well went were what when where which while who why will with word work world would write yes you your zone exam box jazz fox six vote river move never'.split(' ');
const only=s=>W.filter(w=>[...w].every(c=>s.includes(c)));
const L=[['মাঝের সারি: A S D F J K L',['asdf','jkl','fdsa','lkj','sad','lad','ask','fall','all','dad','flask','salad','add','lass','jak','fads']],['ওপরের সারি: Q W E R T Y U I O P',['try','write','quiet','power','your','type','tower','pretty','outer','route','were','quit','you','top','rope','tire','two','wire']],['নিচের সারি: Z X C V B N M',['zoom','exam','cover','never','box','mix','brave','move','next','zinc','bench','vote','cabin','number','maximum','voice','becoming']],['বড় হাতের অক্ষর (Shift)',['India','Kolkata','Delhi','Monday','March','Amit','English','Ganga','Friday','Bengal','Rahul','Nepal','Sunday','Mita','July','Howrah','Patna','Queen','Zakir','Uma']],['সংখ্যা ও চিহ্ন',['1947','2026,','10:30','26','50%','(15)','3.5','1,200','7-8','No.','9','480','365','Rs.','"yes"','64;','12/5','18']],['সবচেয়ে চেনা ছোট শব্দ',W]];
let mode='day',cur=dayNo(),seed=0,les=0,own='',T=[],spans=[],state=[],t0=0,run=false,done=false,tick=0,resW=[];
const hist=()=>load('hist',[]);
const O={min:5,tgt:20,exam:false,nobs:false,...load('opt',{})};
$('tgt').innerHTML=[10,15,20,25,30,35,40,45,50].map(n=>`<option value="${n}">${bn(n)} WPM</option>`).join('');
$('les').innerHTML=L.map((l,i)=>`<option value="${i}">${l[0]}</option>`).join('');
$('min').value=O.min;$('tgt').value=O.tgt;$('exam').checked=O.exam;$('nobs').checked=O.nobs;
const rnd=s=>()=>(s=s*16807%2147483647)/2147483647;
const shuf=(a,r)=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
function words(){
 const need=O.min*60;let a=[];
 if(mode==='day'||mode==='more'){const f=mode==='day'?cur%P.length:-1,ord=shuf(P.map((_,i)=>i),rnd(mode==='day'?cur*97+13:seed)).filter(i=>i!==f);if(f>=0)ord.unshift(f);
  $('ttl').textContent=mode==='day'?`${dayDate(cur)}: ${P[f][0]}`:P[ord[0]][0];
  for(const i of ord){a.push(...P[i][1].split(' '));if(a.length>=need)break}return a}
 if(mode==='drill'){$('ttl').textContent='কিবোর্ড না দেখে ধীরে ধীরে';const r=rnd(seed+les+7);while(a.length<need)a.push(L[les][1][Math.floor(r()*L[les][1].length)]);return a}
 if(mode==='weak'){$('ttl').textContent='ভুল হওয়া শব্দ';const r=rnd(seed+3);while(a.length<need)a.push(resW[Math.floor(r()*resW.length)]);return a}
 $('ttl').textContent='নিজের লেখা';return own.split(/\s+/).filter(Boolean);
}
function build(focus){
 clearInterval(tick);run=false;done=false;t0=0;
 $('les').hidden=mode!=='drill';$('ownBox').hidden=mode!=='own';$('prev').hidden=$('nextd').hidden=mode!=='day';
 $('prev').disabled=cur<=0;$('nextd').disabled=cur>=dayNo();
 document.querySelectorAll('#modes button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===mode));
 T=words();state=T.map(()=>'');$('text').innerHTML=T.map(w=>`<span>${esc(w)}</span>`).join(' ');spans=[...$('text').children];
 $('box').value='';$('box').disabled=!T.length;$('res').hidden=true;$('sheet').hidden=false;$('stop').disabled=true;$('text').scrollTop=0;
 $('kb').hidden=$('hint').hidden=O.exam;$('lt').textContent=clock(O.min*60);$('lw').textContent=$('le').textContent=O.exam?'–':'০';$('lg').textContent=bn(O.tgt);
 paint();if(focus)$('box').focus({preventScroll:true});
}
const clock=s=>bn(Math.floor(s/60)+':'+String(s%60).padStart(2,'0'));
const typed=()=>$('box').value.replace(/^\s+/,'').split(/\s+/);
function live(v){const m=[];let j=0,bad=0;for(let i=0;i<v.length-1;i++){const w=v[i];if(T[j]===w)m[j++]='ok';else{const k=T[j+1]===w?1:T[j+2]===w?2:0;if(k){for(let q=0;q<k;q++){m[j++]='bad';bad++}m[j++]='ok'}else{bad++;if(!(i+1<v.length-1&&v[i+1]===T[j]))m[j++]='bad'}}}return{m,j,bad}}
function paint(){
 const v=typed(),{m,j:ci,bad}=live(v),cw=v[v.length-1];
 T.forEach((w,i)=>{
  let s=O.exam?'':m[i]||'';
  if(i===ci&&!O.exam){const c=cw;spans[i].className='cur';spans[i].innerHTML=[...w].map((ch,k)=>k<c.length?`<i style="font-style:normal" class="${c[k]===ch?'ok':'bad'}">${esc(ch)}</i>`:esc(ch)).join('')+(c.length>w.length?`<i class="bad">${esc(c.slice(w.length))}</i>`:'');state[i]='cur'}
  else if(state[i]!==s){if(state[i]==='cur')spans[i].textContent=w;spans[i].className=s;state[i]=s}
 });
 const sp=spans[ci];if(sp&&!O.exam){const y=sp.offsetTop-50;if(Math.abs($('text').scrollTop-y)>20)$('text').scrollTop=y}
 if(!O.exam){$('le').textContent=bn(bad);const w=T[ci],c=cw;key(!w?'':c.length<w.length?w[c.length]:' ')}
}
const R=[['`1','qaz','l5'],['2','wsx','l4'],['3','edc','l3'],['45','rfvtgb','l2'],['67','yhnujm','r2'],['8','ik,','r3'],['9','ol.','r4'],["0-=","p;/['\\]",'r5']];
const FC={l5:'#ff9fb2',l4:'#ffcf3f',l3:'#7ee0a0',l2:'#7cc4ff',r2:'#c9a7ff',r3:'#7ee0a0',r4:'#ffcf3f',r5:'#ff9fb2'},FN={l5:'বাঁ হাতের কড়ে আঙুল',l4:'বাঁ হাতের অনামিকা',l3:'বাঁ হাতের মধ্যমা',l2:'বাঁ হাতের তর্জনী',r2:'ডান হাতের তর্জনী',r3:'ডান হাতের মধ্যমা',r4:'ডান হাতের অনামিকা',r5:'ডান হাতের কড়ে আঙুল'};
const fing=c=>(R.find(r=>(r[0]+r[1]).includes(c))||[])[2];
const SH={'!':'1','@':'2','#':'3','$':'4','%':'5','^':'6','&':'7','*':'8','(':'9',')':'0','_':'-','+':'=',':':';','"':"'",'<':',','>':'.','?':'/','{':'[','}':']','|':'\\','~':'`'};
const KR=[['`',...'1234567890-=','Back'],['Tab',...'qwertyuiop[]\\'],['Caps',..."asdfghjkl;'",'Enter'],['ShiftL',...'zxcvbnm,./','ShiftR'],[' ']];
$('kb').innerHTML=KR.map(r=>`<div class="kr">${r.map(k=>`<div class="k ${k===' '?'sp':k.length>1?'w':''}" data-k="${esc(k)}" style="--f:${FC[fing(k)]||'#777'}">${k===' '?'Space':k.startsWith('Shift')?'Shift':esc(k.toUpperCase().length===1?k.toUpperCase():k)}</div>`).join('')}</div>`).join('');
const K={};document.querySelectorAll('.k').forEach(e=>K[e.dataset.k]=e);
function key(c){
 document.querySelectorAll('.k.next').forEach(e=>e.classList.remove('next'));if(!c){$('hint').textContent='';return}
 const low=SH[c]||c.toLowerCase(),sh=SH[c]||/[A-Z]/.test(c),f=fing(low);
 if(K[low])K[low].classList.add('next');if(sh&&f)K[f[0]==='l'?'ShiftR':'ShiftL'].classList.add('next');
 $('hint').textContent=c===' '?'এবার Space: বুড়ো আঙুল':f?`এবার ${c}: ${FN[f]}${sh?', অন্য হাতে Shift চেপে':''}`:'';
}
function score(v,sec){
 const n=v.length,m=Math.min(T.length,n+40),D=Array.from({length:n+1},(_,i)=>{const r=new Uint16Array(m+1);r[0]=i;return r});
 for(let j=1;j<=m;j++)D[0][j]=j;
 for(let i=1;i<=n;i++)for(let j=1;j<=m;j++){const part=i===n&&v[n-1]&&T[j-1].startsWith(v[n-1]);D[i][j]=Math.min(D[i-1][j-1]+(v[i-1]===T[j-1]||part?0:1),D[i-1][j]+1,D[i][j-1]+1)}
 let j=0;for(let k=0;k<=m;k++)if(D[n][k]<D[n][j]||(D[n][k]===D[n][j]&&Math.abs(k-n)<Math.abs(j-n)))j=k;
 const err=D[n][j];let i=n;const wr=[];
 while(i>0||j>0){const part=i===n&&j>0&&i>0&&T[j-1].startsWith(v[n-1]);
  if(i&&j&&D[i][j]===D[i-1][j-1]+(v[i-1]===T[j-1]||part?0:1)){if(v[i-1]!==T[j-1]&&!part)wr.push([T[j-1],v[i-1]]);i--;j--}
  else if(i&&D[i][j]===D[i-1][j]+1){wr.push(['',v[i-1]]);i--}else{wr.push([T[j-1],'']);j--}}
 const ch=v.join(' ').length,mn=sec/60;
 return{err,wr:wr.reverse(),gross:ch/5/mn,net:Math.max(0,(ch/5-err)/mn),acc:n?Math.max(0,(n-err)/n*100):0,n};
}
const r1=x=>bn(Math.round(x*10)/10);
function finish(full){
 if(done||!run)return;clearInterval(tick);done=true;run=false;$('box').disabled=true;
 const sec=full?O.min*60:Math.max(1,Math.min(O.min*60,(Date.now()-t0)/1000)),v=$('box').value.trim().split(/\s+/).filter(Boolean);
 if(!v.length)return build(true);
 const s=score(v,sec),ok=s.net>=O.tgt,kept=sec>=30;let h=hist();
 if(kept){h.push({d:Date.now(),net:Math.round(s.net*10)/10,acc:Math.round(s.acc),t:O.tgt,m:mode});h=h.slice(-200);save('hist',h)}
 $('sheet').hidden=true;$('res').hidden=false;
 $('rh').textContent=ok?'টার্গেট পার, খুব ভালো!':s.acc<90?'আগে নির্ভুল করুন, স্পিড আপনিই আসবে':'আর একটু, চালিয়ে যান';
 $('rn').textContent=r1(s.net);$('rm').textContent=`নেট স্পিড, শব্দ প্রতি মিনিট। টার্গেট ${bn(O.tgt)}।`+(kept?'':' ৩০ সেকেন্ডের কম বলে এটা উন্নতির হিসাবে ধরা হল না।');
 $('rs').innerHTML=[[r1(s.gross),'মোট স্পিড'],[r1(s.acc)+'%','নির্ভুল'],[bn(s.n),'টাইপ করা শব্দ'],[bn(s.err),'ভুল শব্দ']].map(x=>`<div><b>${x[0]}</b>${x[1]}</div>`).join('');
 $('rw').innerHTML=s.wr.length?`<div>ভুল শব্দ (আপনি যা লিখেছেন → ঠিকটা)</div><div id="wrong">${s.wr.slice(0,60).map(([a,b])=>`<span>${b?`<del>${esc(b)}</del>`:'বাদ'} → ${a?esc(a):'বাড়তি'}</span>`).join('')}</div>`:'<p>একটাও ভুল নেই!</p>';
 const bad=[...new Set(s.wr.map(x=>x[0]).filter(Boolean))];$('weak').hidden=!bad.length;if(bad.length)resW=bad;
 const real=h.filter(x=>x.m==='day'||x.m==='more'||x.m==='own').slice(-3),goUp=kept&&O.tgt<50&&real.length===3&&real.every(x=>x.net>=O.tgt&&x.t===O.tgt);
 $('up').hidden=!goUp;$('up').textContent=`টার্গেট বাড়িয়ে ${bn(O.tgt+5)} করুন`;
 key('');$('lt').textContent=clock(0);$('lw').textContent=r1(s.net);$('le').textContent=bn(s.err);$('stop').disabled=true;stats();
 $('rh').focus({preventScroll:true});document.querySelector('.typ .t-machine').scrollIntoView();
}
$('box').addEventListener('input',()=>{
 if(done)return;
 if(!run&&$('box').value.trim()){run=true;t0=Date.now();$('stop').disabled=false;tick=setInterval(()=>{const e=(Date.now()-t0)/1000,l=Math.ceil(O.min*60-e);if(l<=0)return finish(true);$('lt').textContent=clock(l);if(!O.exam&&e>3)$('lw').textContent=bn(Math.round($('box').value.length/5/(e/60)))},250)}
 paint();const v=typed(),j=live(v).j;if(j>=T.length||(j===T.length-1&&v[v.length-1]===T[j]))finish(false);
});
$('box').addEventListener('keydown',e=>{if(O.nobs&&(e.key==='Backspace'||e.key==='Delete'))e.preventDefault()});
$('box').addEventListener('beforeinput',e=>{if(O.nobs&&(e.inputType||'').startsWith('delete'))e.preventDefault()});
for(const ev of['paste','drop'])$('box').addEventListener(ev,e=>e.preventDefault());
$('modes').addEventListener('click',e=>{const m=e.target.dataset.m;if(!m)return;mode=m;seed=1+Math.floor(Math.random()*1e9);build(m!=='own');if(m==='own')$('ownT').focus()});
$('prev').onclick=()=>{cur--;build(true)};$('nextd').onclick=()=>{cur++;build(true)};
$('les').onchange=e=>{les=+e.target.value;build(true)};
$('ownGo').onclick=()=>{own=$('ownT').value.replace(/[‘’]/g,"'").replace(/[“”]/g,'"').replace(/[–—]/g,'-').trim();$('ownMsg').textContent=own?'':'আগে কিছু লেখা বসান।';if(own)build(true)};
const opt=()=>save('opt',O);
$('min').onchange=e=>{O.min=+e.target.value;opt();build()};$('tgt').onchange=e=>{O.tgt=+e.target.value;opt();$('lg').textContent=bn(O.tgt);stats()};
$('exam').onchange=e=>{O.exam=e.target.checked;opt();build()};$('nobs').onchange=e=>{O.nobs=e.target.checked;opt()};
$('reset').onclick=$('again').onclick=()=>build(true);$('stop').onclick=()=>finish(false);
$('weak').onclick=()=>{mode='weak';seed=1+Math.floor(Math.random()*1e9);build(true)};
$('up').onclick=()=>{O.tgt+=5;$('tgt').value=O.tgt;opt();build(true);stats()};
function stats(){
 const h=hist(),ds=d=>new Date(d).toDateString(),days=new Set(h.map(x=>ds(x.d)));let k=0;const n=new Date();if(!days.has(n.toDateString()))n.setDate(n.getDate()-1);while(days.has(n.toDateString())){k++;n.setDate(n.getDate()-1)}
 const la=h.slice(-5);$('sum').innerHTML=[[h.length?r1(Math.max(...h.map(x=>x.net))):'–','সেরা স্পিড'],[la.length?r1(la.reduce((a,x)=>a+x.net,0)/la.length):'–','শেষ ৫টির গড়'],[bn(h.length),'মোট টেস্ট'],[bn(k),'টানা দিন']].map(x=>`<div><b>${x[0]}</b>${x[1]}</div>`).join('');draw();
}
function draw(){
 const s=$('ch'),w=s.clientWidth,H=s.clientHeight;if(!w)return;const h=hist().slice(-20),mx=Math.max(O.tgt+10,...h.map(x=>x.net+5)),y=v=>H-24-(v/mx)*(H-40),bw=(w-40)/20;
 s.innerHTML=h.map((x,i)=>`<rect x="${36+i*bw}" y="${y(x.net)}" width="${bw*.7}" height="${H-24-y(x.net)}" fill="${x.net>=x.t?'var(--ink)':'var(--red)'}"/>`).join('')+`<line x1="36" x2="${w}" y1="${H-24}" y2="${H-24}" stroke="var(--line)"/><line x1="36" x2="${w}" y1="${y(O.tgt)}" y2="${y(O.tgt)}" stroke="var(--ink)" stroke-dasharray="5 4"/><text x="4" y="${y(O.tgt)+5}">${bn(O.tgt)}</text><text x="36" y="${H-5}">${h.length?'লাল: টার্গেটের কম, গাঢ়: টার্গেট পার':'প্রথম টেস্ট দিলে এখানে স্পিডের ছবি আসবে'}</text>`;
}
const ro=new ResizeObserver(draw);ro.observe($('ch'));
build(false);stats();
}
