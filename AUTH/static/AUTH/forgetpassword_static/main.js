
  //For Password Section - 
const Pass = document.getElementById('Spass');
const toggleEye = document.getElementById('eye-icon-1');

toggleEye.addEventListener('click', function () {
  if (Pass.type === 'password') 
  {
    Pass.type = 'text';
    toggleEye.classList.remove('fa-eye');
    toggleEye.classList.add('fa-eye-slash');
  } 
  else 
  {
    Pass.type = 'password';
    toggleEye.classList.remove('fa-eye-slash');
    toggleEye.classList.add('fa-eye');
  }
});

const CPass = document.getElementById('Cpass');
const toggleEye2 = document.getElementById('eye-icon-2');

toggleEye2.addEventListener('click', function () {
  if (CPass.type === 'password') 
  {
    CPass.type = 'text';
    toggleEye2.classList.remove('fa-eye');
    toggleEye2.classList.add('fa-eye-slash');
  } 
  else 
  {
    CPass.type = 'password';
    toggleEye2.classList.remove('fa-eye-slash');
    toggleEye2.classList.add('fa-eye');
  }
});