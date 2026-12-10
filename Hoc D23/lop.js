(() => {
  "use strict";
  const {lessons,chapterNames,chapterHours,labs,essays}=window.D23;
  const root=document.querySelector("main");
  const key="d23-cloud-classroom-v1";
  const byId=new Map(lessons.map(l=>[l.id,l]));
  const esc=value=>String(value).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);
  const button=(label,to,alt=false)=>`<a class="btn${alt?" alt":""}" href="#${to}">${esc(label)}</a>`;
  const files=["8. De cuong chi tiet Dien toan dam may.pdf",...Array.from({length:5},(_,i)=>"Cloud_Lect0"+(i+1)+".pdf")];
  const part=ch=>lessons.filter(l=>l.ch===ch);
  function blank(){return {last:"1.1",practice:{},exam:null,lastExam:null,notes:{},checks:{},labs:{}};}
  function shuffled(items){const a=[...items];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
  function permutation(a,allowed){return Array.isArray(a)&&a.length===allowed.length&&new Set(a).size===a.length&&a.every(x=>allowed.includes(x));}
  function restore(){
    const fresh=blank();
    try{
      const v=JSON.parse(localStorage.getItem(key)||"null");
      if(!v||typeof v!=="object")return fresh;
      if(byId.has(v.last))fresh.last=v.last;
      for(const field of ["practice","notes","checks","labs"]){
        if(v[field]&&typeof v[field]==="object"&&!Array.isArray(v[field]))fresh[field]=v[field];
      }
      for(const [field,e] of [["exam",v.exam],["lastExam",v.lastExam]]){
        if(!e||!permutation(e.ids,lessons.map(l=>l.id))||!e.ids.every(id=>permutation(e.order?.[id],[0,1,2]))||!e.answers||typeof e.answers!=="object")continue;
        if(Object.entries(e.answers).some(([id,val])=>!byId.has(id)||![0,1,2].includes(val)))continue;
        if(e.done&&e.ids.some(id=>!(id in e.answers)))continue;
        if(field==="lastExam"&&!e.done)continue;
        fresh[field]=e;
      }
      if(!fresh.lastExam&&fresh.exam?.done)fresh.lastExam=fresh.exam;
    }catch{document.querySelector("#storage-notice").textContent="Trình duyệt chưa đọc được tiến độ cũ. Bạn vẫn có thể học trong phiên này.";}
    return fresh;
  }
  const st=restore();
  function save(){try{localStorage.setItem(key,JSON.stringify(st));}catch{document.querySelector("#storage-notice").textContent="Trình duyệt đang chặn lưu tiến độ. Giữ tab này để tiếp tục buổi học hiện tại.";}}
  function sourceLinks(l){return l.refs.map(([book,page])=>`<a target="_blank" rel="noopener" href="Tài liệu lớp D23/${encodeURIComponent(files[book])}#page=${page}">${book?"Bài giảng "+book:"Đề cương"} · tr. ${page} ↗</a>`).join("");}
  function passed(id){return st.practice[id]?.ok===true;}
  function nav(view){document.querySelectorAll(".top nav a").forEach(a=>{const active=a.hash==="#"+(view==="learn"?"home":view);if(active)a.setAttribute("aria-current","page");else a.removeAttribute("aria-current");});}
  function home(){
    const done=lessons.filter(l=>passed(l.id)).length;
    const missed=st.lastExam?.ids.find(id=>examQuestion(st.lastExam,id).answer!==st.lastExam.answers[id]);
    const next=missed||(passed(st.last)?(lessons.find(l=>!passed(l.id))?.id||st.last):st.last);
    root.innerHTML=`<section class="hero"><div class="hero-copy"><p class="eyebrow">Lớp D23CQCI01-N · Học phần tự chọn</p><h1>Ôn thi Điện toán đám mây</h1><p>Từ một cổng nộp bài quá tải, học cách chọn hạ tầng, giữ dữ liệu và kiểm tra quyền truy cập.</p><div class="actions">${button(missed?"Ôn mục "+missed+" đã sai →":done?"Tiếp tục học →":"Học mục đầu tiên →","learn/"+next)}${button("Vào thi thử","exam",true)}</div></div>
    <div class="media"><video controls playsinline preload="metadata" aria-label="Video ôn bốn chương D23" poster="Hoc D23/mo-dau.jpg" src="Video D23/On-thi-Cloud-D23.mp4"></video><a href="Video D23/On-thi-Cloud-D23.mp4">Mở video 6:18 riêng ↗</a></div></section>
    <section class="panel quizbox"><p class="eyebrow">Đề cương ôn tập được cung cấp</p><h2>13 câu ôn thi tự luận</h2><p>${esc(window.D23.examOutline.format)}.</p>${button("Mở đề cương ôn thi →","outline")}</section>
    <div class="section-head"><h2><a href="#films">Thư viện video</a></h2><span class="muted">${window.D23.films.length} video có thuyết minh tiếng Việt</span></div>
    <div class="grid">${window.D23.films.filter(f=>f.group.startsWith("Chuyên đề")).slice(0,2).map(filmCard).join("")}</div>
    <div class="section-head"><h2>Bốn chương theo đề cương</h2><span class="muted">${done}/${lessons.length} mục đã trả lời đúng khi luyện</span></div>
    <div class="grid">${chapterNames.map((n,i)=>{const list=part(i+1),ok=list.filter(l=>passed(l.id)).length;return `<article class="card"><div class="card-top"><p class="eyebrow">Chương 0${i+1} · ${chapterHours[i]} tiết</p><span class="badge">${ok}/${list.length} mục</span></div><h3><a href="#learn/${list[0].id}">${esc(n)}</a></h3><p class="muted">${["Phân biệt mô hình dịch vụ, kiểu triển khai và cách hai đám mây trao đổi dữ liệu.","Theo hai luồng trong hệ thống, tính công suất và xác định điểm lỗi chung.","Tính thời gian truyền, chọn lưu khối, lưu tệp hoặc lưu đối tượng.","Phân tích rủi ro, mã hóa, bảo vệ hệ điều hành và cách ly máy ảo."][i]}</p><div class="track"><span style="width:${100*ok/list.length}%"></span></div><a href="#learn/${(list.find(l=>!passed(l.id))||list[0]).id}">Học chương ${i+1} →</a> <span aria-hidden="true"> · </span> <a href="#video/${i+1}">Video bài giải</a></article>`;}).join("")}</div>
    <div class="section-head"><h2>Học trong một buổi</h2></div><div class="panel"><p>Xem video tổng quan, tự giải câu hỏi cuối mỗi mục, rồi tính thử với dữ kiện mới và đổi một ký tự để kiểm tra toàn vẹn tệp. Cuối buổi, làm đề 17 câu mới và tự trình bày một tình huống trước khi xem gợi ý chấm.</p><div class="actions">${button("Mở bàn thực hành","lab",true)}${button("Viết lời giải tình huống","essay/1",true)}</div></div>`;
  }
  function options(q,order,action,chosen,mode){
    return `<div class="opts">${order.map((v,i)=>{
      const cls=chosen!=null&&mode==="feedback"?(v===q.answer?" right":v===chosen?" wrong":""):v===chosen?" chosen":"";
      const a=mode==="exam"?`aria-pressed="${v===chosen}"`:"";
      return `<button type="button" class="opt${cls}" data-action="${action}" data-value="${v}" ${a}><span class="letter">${"ABC"[i]}</span>${esc(q.choices[v])}</button>`;
    }).join("")}</div>`;
  }
  function side(id){return `<aside class="side" aria-label="Mục lục">${chapterNames.map((n,i)=>`<details ${Number(id[0])===i+1?"open":""}><summary>Chương ${i+1} · ${n}</summary>${part(i+1).map(l=>`<a href="#learn/${l.id}" ${l.id===id?'aria-current="page"':""}>${l.id} · ${esc(l.title)}</a>`).join("")}</details>`).join("")}</aside>`;}
  function mobileJump(id){
    return `<label class="mobilejump">Chuyển mục <select id="jump">${lessons.map(l=>`<option value="${l.id}" ${l.id===id?"selected":""}>${l.id} · ${esc(l.title)}</option>`).join("")}</select></label>`;
  }
  const filmNames=["Chọn mô hình và kiểm tra liên điều hành","Tính thời gian và nhận ra lỗi từng phần","Tách thời gian truyền và thời gian ghi","Chẩn đoán phân quyền và khôi phục"];
  function filmClock(sec){return Math.floor(sec/60)+":"+String(Math.floor(sec%60)).padStart(2,"0");}
  function filmCard(f){
    return `<article class="card film-card">${f.poster?`<a href="#film/${f.id}" tabindex="-1" aria-hidden="true"><img src="${esc(f.poster)}" width="240" height="135" loading="lazy" alt=""></a>`:""}<div><p class="eyebrow">${esc(f.group)} · ${filmClock(f.duration)}</p><h3><a href="#film/${f.id}">${esc(f.title)} →</a></h3><p class="muted">${esc(f.summary)}</p></div></article>`;
  }
  function filmsPage(){
    const films=window.D23.films;
    const focus=films.filter(f=>window.D23.filmChecks[f.id]||f.group.startsWith("Chuyên đề"));
    const quick=films.filter(f=>!focus.includes(f));
    root.innerHTML=`<h1 class="page-title">Thư viện video</h1><p class="lead">Nếu mới bắt đầu, xem tổng quan bốn chương. Sau đó học từng chuyên đề và tự trả lời trước khi xem lời giải. Cuối buổi, thử sức với đề học bổng.</p>
    <div class="actions">${button("Xem tổng quan 6:18","film/tong-quan")}${button("Làm đề tổng hợp","film/chua-de",true)}</div>
    <div class="section-head"><h2>Học theo chuyên đề</h2></div><div class="grid">${focus.map(filmCard).join("")}</div>
    <div class="section-head"><h2>Tổng quan và bài giải nhanh</h2></div><div class="grid">${quick.map(filmCard).join("")}</div>`;
  }
  function filmPage(id){
    const f=window.D23.films.find(item=>item.id===id);
    if(!f){filmsPage();return;}
    const stem="Video D23/"+f.file;
    const check=window.D23.filmChecks[id];
    const rubricKey="film/"+id;
    const marks=Array.isArray(st.checks[rubricKey])?st.checks[rubricKey]:[];
    const nextFilm=window.D23.films[window.D23.films.indexOf(f)+1];
    root.innerHTML=`<p class="eyebrow">${esc(f.group)} · ${filmClock(f.duration)}</p><h1 class="page-title">${esc(f.title)}</h1><p class="lead">${esc(f.summary)}</p><div class="watch"><video controls playsinline preload="metadata" aria-label="${esc(f.title)}" ${f.poster?'poster="'+esc(f.poster)+'"':""} src="${esc(stem)}.mp4"></video></div>
    <section class="panel"><h2>Mốc trong video</h2><div class="film-cues">${f.chapters.map(([t,label])=>`<button type="button" data-seek="${t}"><span>${filmClock(t)}</span> ${esc(label)}</button>`).join("")}</div></section>
    ${f.rubric?`<details class="panel quizbox" id="oral-rubric"><summary>Tự chấm sau khi trình bày · <span id="oral-score">${f.rubric.filter((_,i)=>marks.includes(i)).length}/${f.rubric.length} ý</span></summary><p>Đánh dấu những ý bạn đã tự giải thích được trước khi nghe lời giải.</p>${f.rubric.map((line,i)=>`<p><label><input type="checkbox" data-oral-mark="${i}" ${marks.includes(i)?"checked":""}> ${esc(line)}</label></p>`).join("")}</details>`:""}
    ${check?`<section class="panel quizbox"><p class="eyebrow">Tự kiểm sau khi xem</p><h2>${esc(check[0])}</h2><div class="opts" id="film-opts">${check[1].map((a,i)=>`<button type="button" class="opt" data-pick="${i}"><span class="letter">${"ABC"[i]}</span>${esc(a)}</button>`).join("")}</div><p id="film-result" class="feedback" role="status"></p></section>`:""}
    <div class="quick">${button("← Thư viện video","films",true)}${button("Luyện mục "+f.lesson,"learn/"+f.lesson,true)}${id==="chua-de"?button("Sang thi thử","exam"):nextFilm?button("Bài tiếp → "+nextFilm.title,"film/"+nextFilm.id,true):""}<a href="${esc(stem)}.srt" download>Phụ đề tiếng Việt (.srt)</a></div>
    ${f.lab?`<div class="quick">${button("Thử đổi dữ kiện · "+labs[f.lab-1].name,"lab/"+f.lab)}</div>`:""}
    ${f.integrityPreset?`<div class="quick">${button("Thực hành với đúng phiếu K42 trong video","integrity/"+f.integrityPreset)}</div>`:""}
    <div class="source">${byId.has(f.lesson)?sourceLinks(byId.get(f.lesson)):""}</div>`;
    const video=root.querySelector("video");
    if(f.rubric)root.querySelector("#oral-rubric").addEventListener("change",()=>{
      const selected=[...root.querySelectorAll("[data-oral-mark]:checked")].map(el=>Number(el.dataset.oralMark));
      st.checks[rubricKey]=selected;
      root.querySelector("#oral-score").textContent=selected.length+"/"+f.rubric.length+" ý";
      save();
    });
    root.querySelector(".film-cues").addEventListener("click",e=>{
      const chapter=e.target.closest("button[data-seek]");
      if(!chapter)return;
      const seek=()=>{video.currentTime=Number(chapter.dataset.seek);video.play().catch(()=>video.focus());};
      if(video.readyState>=1)seek();
      else video.addEventListener("loadedmetadata",seek,{once:true});
    });
    if(check)root.querySelector("#film-opts").addEventListener("click",e=>{
      const picked=e.target.closest("button[data-pick]");if(!picked)return;
      const correct=Number(picked.dataset.pick)===check[2];
      const result=root.querySelector("#film-result");
      for(const option of root.querySelectorAll("[data-pick]")){
        option.classList.toggle("right",option===picked&&correct);
        option.classList.toggle("wrong",option===picked&&!correct);
      }
      result.className=correct?"feedback":"feedback bad";
      result.textContent=(correct?"Đúng. ":"Đáp án phù hợp là "+check[1][check[2]]+". ")+check[3];
    });
  }
  function videoPage(raw){
    const ch=chapterNames[Number(raw)-1]?Number(raw):1;
    const stem="Video D23/Bai-giai-chuong-"+ch;
    root.innerHTML=`<p class="eyebrow">Xưởng giải bài · Chương ${ch}</p><h1 class="page-title">${filmNames[ch-1]}</h1><div class="watch"><video controls playsinline preload="metadata" aria-label="Bài giải chương ${ch}" src="${stem}.mp4"></video></div><div class="quick">${button("Học từng mục","learn/"+ch+".1")} ${button("Luyện tự luận chương "+ch,"essay/"+ch,true)}<a href="${stem}.srt">Tải phụ đề</a></div>`;
  }
  function lessonPage(id){
    const l=byId.get(id)||lessons[0];st.last=l.id;save();const ix=lessons.indexOf(l);
    const relatedFilms=window.D23.films.filter(f=>f.lesson===l.id&&f.group.startsWith("Chuyên đề"));
    root.innerHTML=`<div class="study">${side(l.id)}<article class="lesson">${mobileJump(l.id)}<p class="eyebrow">Chương ${l.ch} · Mục ${l.id} / Đề cương</p><h1>${esc(l.title)}</h1><div class="reading panel"><p class="concept">${esc(l.lead)}</p><p>${esc(l.mechanism)}</p><div class="example"><h3>Ví dụ đã giải</h3><p>${esc(l.example)}</p></div><div class="limit"><h3>Điều kiện cần nhớ</h3><p>${esc(l.limit)}</p></div></div><div class="source">${sourceLinks(l)}<a href="#video/${l.ch}">Video bài giải chương ${l.ch} →</a></div>
    ${relatedFilms.length?`<div class="source" aria-label="Video chuyên đề">${relatedFilms.map(f=>`<a href="#film/${esc(f.id)}">Xem video · ${esc(f.title)} (${filmClock(f.duration)}) →</a>`).join("")}</div>`:""}
    <section class="panel quizbox" aria-label="Câu tự kiểm"><p class="eyebrow">Tự kiểm · ${l.id}</p><h3>${esc(l.practice.prompt)}</h3><div id="practice-opts">${options(l.practice,[0,1,2],"practice",null)}</div><div class="feedback" id="feedback" role="status"></div></section>
    <div class="pager">${button(ix?"← Mục trước":"← Lộ trình",ix?"learn/"+lessons[ix-1].id:"home",true)}${button(ix===lessons.length-1?"Sang thi thử →":"Mục tiếp →",ix===lessons.length-1?"exam":"learn/"+lessons[ix+1].id)}</div></article></div>`;
  }
  function practice(id,value){
    const l=byId.get(id);if(!l)return;
    const prev=st.practice[id]||{},ok=value===l.practice.answer;
    st.practice[id]={ok,tries:(Number(prev.tries)||0)+1,wrong:(Number(prev.wrong)||0)+(ok?0:1)};save();
    const f=document.querySelector("#feedback");
    document.querySelector("#practice-opts").innerHTML=options(l.practice,[0,1,2],"practice",value,"feedback");
    f.className="feedback"+(ok?"":" bad"); f.textContent=(ok?"Đúng. ":"Bạn chọn “"+l.practice.choices[value]+"”. Đáp án đúng là “"+l.practice.choices[l.practice.answer]+"”. ")+l.practice.why;
    document.querySelectorAll("#practice-opts button").forEach(b=>b.disabled=true);
    if(!ok){const a=document.createElement("button");a.className="linkbtn";a.dataset.action="retry";a.textContent="Thử trả lời lại";f.append(document.createElement("br"),a);}
  }
  const labValues={};
  function labPage(raw){
    const i=Number(raw||1)-1;const ix=labs[i]?i:0;const lab=labs[ix];const vals=labValues[ix]||{};
    root.innerHTML=`<p class="eyebrow">Bài tập có số liệu</p><h1 class="page-title">Bàn thực hành</h1><div class="labtabs">${labs.map((l,j)=>`<a href="#lab/${j+1}" ${j===ix?'aria-current="page"':""}>${l.name}</a>`).join("")}<a href="#integrity">Kiểm tra toàn vẹn</a></div><h2>${lab.title}</h2><p class="lead">${lab.desc}</p><div class="twocol"><div class="panel"><h3>Dữ kiện</h3>${lab.fields.map(([id,label,v,lo,hi])=>`<label class="formline">${label} <small>(${lo}–${hi})</small><input type="number" data-field="${id}" min="${lo}" max="${hi}" step="1" value="${esc(vals[id]??v)}"></label>`).join("")}</div><div class="panel"><h3>Kết quả theo dữ kiện</h3><div id="lab-result" aria-live="polite"></div><div class="example"><h3>Thử thách</h3><p>${lab.challenge}</p></div><button class="btn" data-action="lab-check">Kiểm tra cấu hình</button> <div class="feedback" id="lab-feedback" role="status"></div><p><a href="#learn/${lab.link}">Ôn lại kiến thức liên quan →</a></p></div></div>`;calcLab(ix,false);
  }
  function calcLab(ix,check){
    const lab=labs[ix]||labs[0],vals={};let valid=true;
    const stored={};
    for(const inp of root.querySelectorAll("[data-field]")){
      const v=inp.valueAsNumber;stored[inp.dataset.field]=inp.value;vals[inp.dataset.field]=v;
      if(!Number.isInteger(v)||!inp.validity.valid)valid=false;
    }
    labValues[ix]=stored;const res=document.querySelector("#lab-result"),f=document.querySelector("#lab-feedback");
    f.textContent="";f.className="feedback";
    if(!valid){res.textContent="Nhập số nguyên trong giới hạn ghi ở mỗi ô để xem kết quả.";return;}
    const [big,sub]=lab.calculate(vals);res.innerHTML=`<p class="resultnum">${esc(big)}</p><p>${esc(sub)}</p>`;
    if(check){const ok=lab.target(vals);f.className="feedback"+(ok?"":" bad");f.textContent=ok?"Đạt thử thách. Cấu hình thỏa điều kiện của đề.":lab.hint;if(ok){st.labs[ix]=true;save();}}
  }
  function examQuestion(e,id){return e.bank==="B"?window.D23.examB[id]:byId.get(id).exam;}
  function resetExam(){const ids=shuffled(lessons.map(l=>l.id));const bank=st.lastExam&&st.lastExam.bank!=="B"?"B":"A";st.exam={ids,bank,answers:{},order:Object.fromEntries(ids.map(id=>[id,shuffled([0,1,2])])),done:false};save();}
  function examPage(raw){
    const e=st.exam;
    if(!e){root.innerHTML=`<p class="eyebrow">Tự đánh giá bốn chương</p><h1 class="page-title">Đề thi thử</h1><div class="panel"><h2>17 câu tình huống</h2><p>Hai bộ đề luân phiên qua từng lần làm. Mỗi mục đề cương có một câu khác với câu tự kiểm. Bạn được đổi đáp án trước khi nộp. Kết quả hiển thị theo chương và dẫn về đúng mục cần ôn. Đây là đề tự biên soạn.</p><button class="btn" data-action="start-exam">Bắt đầu làm đề</button></div>`;return;}
    if(e.done){examResult(e);return;}
    const ix=Math.max(0,Math.min(e.ids.length-1,(Number(raw)||1)-1)),id=e.ids[ix],l=byId.get(id);
    const n=Object.keys(e.answers).length, question=examQuestion(e,id);
    root.innerHTML=`<p class="eyebrow">Đề ${e.bank==="B"?"B":"A"} · Đã chọn ${n}/${e.ids.length}</p><h1 class="page-title">Thi thử</h1><div class="examnav" aria-label="Chuyển câu">${e.ids.map((v,j)=>`<a href="#exam/${j+1}" aria-label="Câu ${j+1}" ${ix===j?'aria-current="step"':""} class="${v in e.answers?"answered":""}">${j+1}</a>`).join("")}</div>
    <div class="panel"><p class="eyebrow">Câu ${ix+1} · Chương ${l.ch}</p><h2>${esc(question.prompt)}</h2>${options(question,e.order[id],"exam-answer",e.answers[id],"exam")}<div class="pager">${ix?button("← Trước","exam/"+ix,true):"<span></span>"}${ix<e.ids.length-1?button("Câu tiếp →","exam/"+(ix+2)):""}</div></div>
    <div class="quick"><button class="btn" data-action="submit-exam">Nộp bài</button></div><p id="exam-status" role="status"></p>`;
  }
  function examResult(e){
    const correct=id=>examQuestion(e,id).answer===e.answers[id],total=e.ids.filter(correct).length;
    root.innerHTML=`<p class="eyebrow">Kết quả đề tự luyện ${e.bank==="B"?"B":"A"}</p><h1 class="page-title">Đúng ${total} / ${e.ids.length} câu</h1><div class="grid">${chapterNames.map((name,i)=>`<div class="card"><h3>${name}</h3><p>${part(i+1).filter(l=>correct(l.id)).length}/${part(i+1).length} câu đúng</p></div>`).join("")}</div>
    <div class="section-head"><h2>Đối chiếu từng câu</h2></div><div class="rowlist">${e.ids.map((id,i)=>{const l=byId.get(id),q=examQuestion(e,id);return `<details class="panel" ${correct(id)?"":"open"}><summary>Câu ${i+1} · ${correct(id)?"Đúng":"Cần ôn"} · ${l.title}</summary><p>${esc(q.prompt)}</p><p>Bạn chọn: <b>${esc(q.choices[e.answers[id]])}</b>. Đáp án: <b>${esc(q.choices[q.answer])}</b>.</p><p>${esc(q.why)}</p><a href="#learn/${id}">Học lại mục ${id} →</a></details>`}).join("")}</div>
    <div class="quick">${button("Luyện tự luận","essay/1")}<button class="btn alt" data-action="new-exam">Làm bộ tình huống ${e.bank==="B"?"A":"B"} →</button></div>`;
  }
  function review(){
    const failed=lessons.filter(l=>st.practice[l.id]?.ok===false||(st.lastExam&&st.lastExam.answers[l.id]!==examQuestion(st.lastExam,l.id).answer));
    root.innerHTML=`<p class="eyebrow">Nhớ lại và giải thích</p><h1 class="page-title">Ôn lại</h1><div class="panel"><h2>Câu cần xem lại</h2>${failed.length?`<div class="rowlist">${failed.map(l=>`<a href="#learn/${l.id}">${l.id} · ${l.title} →</a>`).join("")}</div>`:"<p>Hiện chưa có mục được ghi nhận trả lời sai. Bạn có thể làm một đề mới để xác định phần cần ôn.</p>"}<p class="section-note">Danh sách lấy từ lần tự kiểm gần nhất và đề thi đã nộp gần nhất.</p></div>
    <div class="section-head"><h2>Tự luận theo tình huống</h2></div><div class="grid">${essays.map((s,i)=>`<article class="card"><p class="eyebrow">Chương ${i+1}</p><h3><a href="#essay/${i+1}">${s[0]} →</a></h3></article>`).join("")}</div>`;
  }
  function essayPage(raw){
    const i=Number(raw)-1;const ix=essays[i]?i:0;const s=essays[ix];const selected=Array.isArray(st.checks[ix])?st.checks[ix]:[];
    root.innerHTML=`<p class="eyebrow">Tự luận · Chương ${ix+1}</p><h1 class="page-title">${s[0]}</h1><div class="panel"><p class="lead">${s[1]}</p><label class="formline" for="essay">Lời giải của bạn</label><textarea id="essay" class="answertext" placeholder="Nêu dữ kiện, lập luận, quyết định và cách kiểm tra."></textarea><details id="rubric"><summary>Đối chiếu với 3 ý chấm</summary><p>Tự đánh dấu các ý bạn đã giải thích được.</p>${s[2].map((x,j)=>`<p><label><input type="checkbox" data-check="${j}" ${selected.includes(j)?"checked":""}> ${x}</label></p>`).join("")}</details></div><div class="quick">${button("← Danh sách ôn lại","review",true)}${ix+1<essays.length?button("Tình huống tiếp →","essay/"+(ix+2)):""}</div>`;
    document.querySelector("#essay").value=typeof st.notes[ix]==="string"?st.notes[ix]:"";
  }
  function outlinePage(){
    const outline=window.D23.examOutline;
    root.innerHTML=`<p class="eyebrow">Môn Điện toán đám mây</p><h1 class="page-title">Đề cương ôn thi</h1><div class="panel"><p class="concept">${esc(outline.format)}.</p><p>13 câu dưới đây được chép từ ảnh đề cương ôn tập bạn cung cấp. Các liên kết bài học được bổ sung để hỗ trợ ôn tập, chưa phải đáp án đầy đủ cho từng câu.</p><a href="${esc(outline.image)}" target="_blank" rel="noopener">Xem ảnh đề cương gốc ↗</a></div>
    <div class="section-head"><h2>13 câu ôn tập</h2></div><ol class="outline-list">${outline.questions.map((q,i)=>`<li class="panel" id="outline-question-${i+1}"><h3>Câu ${i+1}</h3><p>${esc(q.prompt)}</p>${q.lessons.length?`<div class="source" aria-label="Bài học liên quan câu ${i+1}">${q.lessons.map(id=>`<a href="#learn/${id}">${esc(id+" · "+byId.get(id).title)} →</a>`).join("")}</div>`:"<p class=\"section-note\">Phần đăng ký tài khoản chưa có bài hướng dẫn riêng trong tài liệu hiện tại.</p>"}</li>`).join("")}</ol><div class="quick">${button("← Lộ trình","home",true)}${button("Luyện viết tự luận","essay/1",true)}</div>`;
  }
  function sources(){
    const names=["Đề cương Điện toán đám mây","Bài 1 · Tổng quan","Bài 2 · Hạ tầng và phân loại","Bài 3 · Công nghệ ảo hóa","Bài 4 · Bảo mật","Bài 5 · Ví dụ AWS"];
    const pages=[4,14,7,13,35,13];
    root.innerHTML=`<p class="eyebrow">Tài liệu D23</p><h1 class="page-title">Đối chiếu với bài gốc</h1><p class="lead">17 mục học lấy theo chương 1–4 trong đề cương PTIT năm 2021. Số tiết lần lượt là 4, 12, 8 và 6. Các tình huống, số liệu và đề tự luyện trên trang do người biên soạn đặt.</p><div class="panel"><h2>Đề cương ôn tập · 13 câu tự luận</h2><p>${esc(window.D23.examOutline.format)}.</p><a href="#outline">Đọc đề cương ôn thi →</a> · <a href="${esc(window.D23.examOutline.image)}" target="_blank" rel="noopener">Xem ảnh gốc ↗</a></div><div class="section-head"><h2>Đề cương học phần và bài giảng</h2></div><div class="grid">${names.map((n,i)=>`<article class="card"><h3>${n}</h3><a target="_blank" rel="noopener" href="Tài liệu lớp D23/${encodeURIComponent(files[i])}#page=${pages[i]}">Mở PDF lớp ở trang ${pages[i]} ↗</a></article>`).join("")}</div><div class="section-head"><h2>Tài liệu đối chiếu bổ sung</h2></div><div class="panel"><p>Chỉ các liên kết bên dưới cần Internet.</p><ul><li><a target="_blank" rel="noopener" href="https://csrc.nist.gov/pubs/sp/800/145/final">NIST SP 800-145 · Năm đặc trưng và các mô hình cloud</a></li><li><a target="_blank" rel="noopener" href="https://aws.amazon.com/compare/the-difference-between-block-file-object-storage/">AWS · So sánh lưu khối, lưu tệp và lưu đối tượng</a></li><li><a target="_blank" rel="noopener" href="https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_planning_for_recovery_objective_defined_recovery.html">AWS Well-Architected · RTO và RPO</a></li></ul></div>`;
  }
  function route(){const [view,raw]=location.hash.slice(1).split("/");return {view:view||"home",raw};}
  function show(focus=false){
    const {view,raw}=route();nav(view==="essay"?"review":view==="film"?"films":view==="video"?"home":view==="integrity"?"lab":view);
    if(view==="learn")lessonPage(raw);else if(view==="outline")outlinePage();else if(view==="films")filmsPage();else if(view==="film")filmPage(raw);else if(view==="lab")labPage(raw);else if(view==="exam")examPage(raw);else if(view==="review")review();else if(view==="essay")essayPage(raw);else if(view==="video")videoPage(raw);else if(view==="integrity")window.D23.openIntegrity(root,raw);else if(view==="sources")sources();else home();
    if(focus){root.focus({preventScroll:true});window.scrollTo(0,0);}
  }
  root.addEventListener("click",ev=>{
    const b=ev.target.closest("button[data-action]");if(!b)return;const {raw}=route(),a=b.dataset.action,v=Number(b.dataset.value);
    if(a==="practice")practice(st.last,v);
    if(a==="retry"){lessonPage(st.last);root.querySelector("#practice-opts button").focus();}
    if(a==="lab-check")calcLab((labs[Number(raw||1)-1]?Number(raw||1):1)-1,true);
    if(a==="start-exam"||a==="new-exam"){resetExam();if(location.hash!=="#exam/1")location.hash="exam/1";else show(true);}
    if(a==="exam-answer"){
      const ix=Math.max(0,Math.min(st.exam.ids.length-1,(Number(raw)||1)-1));st.exam.answers[st.exam.ids[ix]]=v;save();examPage(raw);root.querySelector(`[data-value="${v}"]`).focus();
    }
    if(a==="submit-exam"){
      const e=st.exam;const first=e.ids.findIndex(id=>!(id in e.answers));
      if(first>=0){document.querySelector("#exam-status").innerHTML=`Còn câu chưa làm. <a href="#exam/${first+1}">Đến câu ${first+1} →</a>`;return;}
      e.done=true;st.lastExam=e;save();show(true);
    }
  });
  root.addEventListener("input",ev=>{const el=ev.target,{view,raw}=route();const ix=(Number(raw)||1)-1;
    if(view==="lab"&&el.dataset.field)calcLab(labs[ix]?ix:0,false);
    if(view==="essay"&&el.id==="essay"){st.notes[essays[ix]?ix:0]=el.value;save();}
    if(view==="essay"&&el.matches("[data-check]")){st.checks[essays[ix]?ix:0]=[...root.querySelectorAll("[data-check]:checked")].map(k=>Number(k.dataset.check));save();}
  });
  root.addEventListener("change",ev=>{if(ev.target.id==="jump"&&byId.has(ev.target.value))location.hash="learn/"+ev.target.value;});
  window.addEventListener("hashchange",()=>show(true));show();
})();
