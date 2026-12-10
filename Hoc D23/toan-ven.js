/* Phòng học chạy trực tiếp trên tệp đã mở. SHA-256 do Web Crypto của trình duyệt tính. */
window.D23.openIntegrity = function(root,preset) {
  const k42=preset==="phieu-k42";
  const approved="919183d5b4fc7d91c0a5d5621257c3bfe7b88f0a2a6139aea4f85700e32be19f";
  root.innerHTML=`<p class="eyebrow">Thực hành tại máy · Mục 4.2</p>
    <h1 class="page-title">Đổi một ký tự, kiểm tra dấu vân tay</h1>
    <p class="lead">${k42?"Phiếu K42 đã duyệt ghi 08. Hãy so bản đang nhập với mốc thử do bạn tạo và mốc của phiếu đã duyệt.":"Hãy tạo mốc cho một bài nộp, sửa điểm từ 8 thành 9 rồi đối chiếu."} Trình duyệt tính SHA-256 trực tiếp trên phần văn bản bạn nhập.</p>
    <div class="twocol"><section class="panel"><h2>Bản đang kiểm tra</h2>
    <label class="formline" for="sample">Văn bản thử</label><textarea class="answertext" id="sample" spellcheck="false">${k42?"K42|08":"Mã bài N17 — điểm: 8"}</textarea>
    <div class="actions"><button type="button" class="btn" id="make-baseline">${k42?"1. Tạo mốc thử từ ô nhập":"1. Tạo mốc tin cậy"}</button>
      <button type="button" class="btn alt" id="compare-hash" disabled>2. Đối chiếu bản hiện tại</button></div></section>
    <section class="panel"><h2>Kết quả</h2><p class="section-note">Mốc bạn tạo chỉ tồn tại khi bạn đang mở bài thực hành này.</p>
      <p>${k42?"Mốc thử do bạn tạo":"Mốc SHA-256"}<br><code id="baseline-value" class="hash">Chưa tạo</code></p>
      <p>Bản vừa kiểm tra<br><code id="current-value" class="hash">Chưa kiểm tra</code></p>
      <p class="feedback" id="hash-feedback" role="status"></p>
      ${k42?`<p>Mốc của phiếu 08 đã duyệt trong ví dụ<br><code class="hash">${approved}</code></p><p class="feedback" id="approval-result" role="status"></p>`:""}</section></div>
    ${k42?`<section class="panel"><h2>Làm lại thí nghiệm K42</h2><ol><li>Tạo mốc cho <code>K42|08</code> và đối chiếu. Quan sát số byte và hai kết quả.</li><li>Thử <code>K42|09</code>, rồi trả lại <code>K42|08</code> và nhấn Enter một lần ở cuối. Đối chiếu sau mỗi lần sửa.</li><li>Nhập <code>K42|09</code>, tạo lại mốc thử rồi đối chiếu. Giải thích vì sao cùng một phiếu khớp mốc thử nhưng khác mốc đã duyệt.</li></ol><a href="#film/doi-chieu-phieu-k42">Xem lại video phiếu K42 →</a></section>`:""}
    <div class="panel">${k42?"":`<h2>Tự kiểm chứng</h2><ol><li>Tạo mốc rồi bấm đối chiếu ngay. Hai giá trị phải khớp.</li><li>Sửa một ký tự và đối chiếu lại. Quan sát giá trị băm và kết quả.</li><li>Gõ lại chính xác nội dung ban đầu. Dấu cách, dấu tiếng Việt và xuống dòng cũng là dữ liệu.</li></ol>`}
    <details><summary>Điều thí nghiệm chứng minh được</summary><p>Đối chiếu với mốc đáng tin giúp phát hiện nội dung đã đổi. Nếu người sửa thay được cả nội dung lẫn mốc, một mình phép so sánh này chưa xác nhận được nguồn gốc. Hàm băm cũng không giữ bí mật văn bản.</p></details></div>
    <div class="quick"><a class="btn alt" href="#lab">← Bàn thực hành</a><a class="btn" href="#learn/4.2">Ôn mã hóa và tính toàn vẹn →</a></div>`;
  const input=root.querySelector("#sample"),make=root.querySelector("#make-baseline"),check=root.querySelector("#compare-hash");
  const a=root.querySelector("#baseline-value"),b=root.querySelector("#current-value"),status=root.querySelector("#hash-feedback");
  const comparison=root.querySelector("#approval-result");
  if(!window.crypto?.subtle){make.disabled=true;status.textContent="Mở tệp bài học trong Chrome hoặc Edge trên máy để sử dụng Web Crypto.";return;}
  let baseline=null,job=0;
  async function digest(isBaseline){
    const seq=++job,text=input.value;
    try{
      const inputBytes=new TextEncoder().encode(text);
      const bytes=await crypto.subtle.digest("SHA-256",inputBytes);
      if(seq!==job||!root.contains(input))return;
      const hex=Array.from(new Uint8Array(bytes),x=>x.toString(16).padStart(2,"0")).join("");
      status.className="feedback";
      if(isBaseline){baseline=hex;a.textContent=hex;b.textContent="Chưa kiểm tra";check.disabled=false;status.textContent="Đã tạo mốc từ văn bản hiện tại.";}
      else{b.textContent=hex;status.classList.toggle("bad",hex!==baseline);status.textContent=hex===baseline?"Khớp mốc. Hai chuỗi byte cho cùng giá trị băm.":"Khác mốc. Nội dung hiện tại đã thay đổi so với bản gốc.";}
      if(comparison){
        comparison.classList.toggle("bad",!isBaseline&&hex!==approved);
        comparison.textContent=isBaseline?"Đối chiếu để so bản hiện tại với cả hai mốc.":inputBytes.length+" byte UTF-8 · "+(hex===approved?"Khớp mốc phiếu đã duyệt.":"Khác mốc phiếu đã duyệt.");
      }
    }catch{status.textContent="Trình duyệt không tính được giá trị băm. Hãy thử mở bằng Chrome hoặc Edge.";}
  }
  make.addEventListener("click",()=>digest(true));check.addEventListener("click",()=>digest(false));
  input.addEventListener("input",()=>{job++;b.textContent="Chưa kiểm tra bản đang sửa";if(comparison)comparison.textContent="";status.textContent=baseline?"Đã sửa văn bản. Bấm đối chiếu để tính lại.":"";});
};
