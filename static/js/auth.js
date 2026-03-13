
function signupUser(){
fetch('/signup/',{
method:'POST',
headers:{'Content-Type':'application/x-www-form-urlencoded'},
body:`username=${username.value}&email=${email.value}&password=${password.value}`
})
.then(r=>r.json())
.then(d=>alert(d.message))
}

function loginUser(){
fetch('/login/',{
method:'POST',
headers:{'Content-Type':'application/x-www-form-urlencoded'},
body:`username=${username.value}&password=${password.value}`
})
.then(r=>r.json())
.then(d=>{
if(d.message){window.location.href='/dashboard/'}
else{alert(d.error)}
})
}
