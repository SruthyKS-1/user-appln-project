
function showAlert(){

   var username = document.getElementById('username').value;
   var email = document.getElementById('email').value;
   var password = document.getElementById('password').value;
   var cpassword = document.getElementById('cpassword').value;

    if(!username || !email || !password || !cpassword)
    {
        alert("Please fill out the fields");
    }
    else{
        alert("Registration successful");
    }

}


