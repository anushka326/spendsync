function login(){

let email=document.getElementById("email").value
let password=document.getElementById("password").value
let mode=document.getElementById("mode").value

if(mode==="family"){

window.location="/create-family"

}else{

alert("Personal mode not implemented yet")

}

}


function generateMembers(){

let count=document.getElementById("member_count").value

let container=document.getElementById("members")

container.innerHTML=""

for(let i=1;i<=count;i++){

container.innerHTML+=`

<input type="text" placeholder="Member ${i} Name" class="member_name">
<input type="email" placeholder="Member ${i} Email" class="member_email">

`

}

}

generateMembers()


function createFamily(){

let family_name=document.getElementById("family_name").value
let admin_email=document.getElementById("admin_email").value

let names=document.querySelectorAll(".member_name")
let emails=document.querySelectorAll(".member_email")

let members=[]

for(let i=0;i<names.length;i++){

members.push({

name:names[i].value,
email:emails[i].value

})

}

fetch("/family/create",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

family_name:family_name,
admin_email:admin_email,
members:members

})

})
.then(res=>res.json())
.then(data=>{

localStorage.setItem("family_id",data.family_id)

window.location="/dashboard"

})

}


function uploadReceipt(){

let text=document.getElementById("ocr_text").value
let family_id=localStorage.getItem("family_id")

fetch("/receipt/upload_family",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

family_id:family_id,
ocr_text:text

})

})
.then(res=>res.json())
.then(data=>{

displayExpenses(data.data.items)

})

}


function displayExpenses(items){

let table=document.getElementById("expenseTable")

table.innerHTML=""

items.forEach(item=>{

table.innerHTML+=`

<tr>
<td>${item.item}</td>
<td>${item.category}</td>
<td>${item.assigned_member}</td>
<td>${item.price}</td>
<td>${item.date}</td>
<td>${item.time}</td>
</tr>

`

})

}