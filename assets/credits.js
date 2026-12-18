(function(){
/* 그림마다 실제로 만든 도구를 꼬리표로 붙입니다. 규칙은 생성 기록(data/)과 검수 기록에 맞춥니다. */
var R=[["assets/img/(78|78s|steps|ex)/", "LOCAL · Qwen 2.1", "q21"], ["assets/img/card_7-8\\.", "LOCAL · Qwen 2.1", "q21"], ["assets/img/77/(m\\d\\d|cov_a|cov_b|x_)", "LOCAL · Qwen 2.1", "q21"], ["assets/img/(77/sc77_|card_7-7\\.|77/card_7-7\\.)", "GPT 이미지 API", "gpt"], ["assets/img/(cover_series|card_7-[1-6])\\.", "Genspark", "gs"]];
var css=".gen-badge{position:absolute;left:6px;top:6px;z-index:3;color:#fff;font:700 10.5px/1 system-ui,sans-serif;padding:4px 6px;border-radius:3px;letter-spacing:.02em;pointer-events:none;white-space:nowrap}.gen-badge.q21{background:#0f766e}.gen-badge.q2511{background:#7c3aed}.gen-badge.gpt{background:#1d4ed8}.gen-badge.gs{background:#b45309}.gen-wrap{display:block;position:relative}";
var st=document.createElement("style");st.textContent=css;document.head.appendChild(st);
function lab(img){
  var s=img.getAttribute("src")||"",i,p,f,b,w;
  if(img.getAttribute("data-gen-src")===s)return;
  if(img._genB){img._genB.remove();img._genB=null}
  for(i=0;i<R.length;i++){if(new RegExp(R[i][0]).test(s))break}
  if(i===R.length)return;
  img.setAttribute("data-gen-src",s);img.setAttribute("data-gen",R[i][1]);
  img.title="생성: "+R[i][1];
  f=img.closest("figure");
  if(f&&f.querySelector(".lbadge"))return; /* 이미 꼬리표가 있는 갤러리 */
  p=img.parentNode;if(!p)return;
  /* 한 상자에 그림이 여럿이면(나란히 비교) 그림마다 감싸서 각자 꼬리표 */
  if(p.querySelectorAll(":scope>img").length>1&&!p.classList.contains("gen-wrap")){
    w=document.createElement("span");w.className="gen-wrap";p.insertBefore(w,img);w.appendChild(img);p=w}
  if(getComputedStyle(p).position==="static")p.style.position="relative";
  b=document.createElement("span");b.className="gen-badge "+R[i][2];b.textContent=R[i][1];
  p.insertBefore(b,img.nextSibling);img._genB=b;
  if(img.getAttribute("data-gen-side")==="right"){b.style.left="auto";b.style.right="6px"}
}
function scan(n){if(n.nodeType!==1)return;if(n.tagName==="IMG")lab(n);else n.querySelectorAll("img").forEach(lab)}
function go(){scan(document.body);new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==="attributes"){if(m.target.tagName==="IMG")lab(m.target)}else m.addedNodes.forEach(scan)})}).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:["src"]})}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();
})();
