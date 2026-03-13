
function addTask(){
fetch('/create-task/',{
method:'POST',
headers:{'Content-Type':'application/x-www-form-urlencoded'},
body:`title=${title.value}&description=${description.value}`
})
.then(r=>r.json())
.then(d=>{loadTasks()})
}

function loadTasks(){
fetch('/tasks/')
.then(r=>r.json())
.then(tasks=>{
let list=document.getElementById('taskList')
list.innerHTML=''
tasks.forEach(t=>{
let li=document.createElement('li')

li.innerHTML=`
<b>${t.title}</b> - ${t.description}
<br>
${t.completed ? "✅ Completed" : ""}
<button onclick="completeTask(${t.id})">Complete</button>
<button onclick="deleteTask(${t.id})">Delete</button>
`
list.appendChild(li)
})
})
}

function completeTask(id){
fetch('/complete/'+id+'/').then(loadTasks)
}

function deleteTask(id){
fetch('/delete/'+id+'/').then(loadTasks)
}

function logoutUser(){window.location.href='/logout/'}

loadTasks()
