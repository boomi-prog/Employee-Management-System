const pattern=document.getElementById("userpattern");
    pattern.addEventListener("input",function(){
        this.value=this.value.replace(/[^a-zA-Z]/g,"");
    }
)
  const password=document.getElementById("pwd");
    const eyeIcon=document.getElementById("eyeShowicon")
    eyeIcon.addEventListener("click",function(){
      if(password.type=="password")
    {
        password.type="text"
        eyeIcon.classList.replace("bi-eye-slash-fill","bi-eye-fill")
    }
    else{
      password.type="Password"
      eyeIcon.classList.replace("bi-eye-fill","bi-eye-slash-fill",)
    }
    })