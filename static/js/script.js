document.querySelectorAll(".severity").forEach(badge=>{
let text = badge.innerText.toLowerCase();

if(text=="critical") badge.style.background="red";
else if(text=="high") badge.style.background="orange";
else if(text=="medium") badge.style.background="yellow";
else badge.style.background="green";

});