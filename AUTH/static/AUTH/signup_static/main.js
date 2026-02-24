// For Display List of Category...

document.addEventListener("DOMContentLoaded", function () {
    const selectPanel = document.querySelector('.dept-box');
    const inputField = selectPanel.querySelector('.in');
    const arrowIcon = selectPanel.querySelector('.arrow');
    const optionsContainer = selectPanel.querySelector('.options-container');
    const options = selectPanel.querySelectorAll('.option');
  
    arrowIcon.addEventListener('click', function() {
      optionsContainer.style.display = (optionsContainer.style.display === 'block') ? 'none' : 'block'; 
      if((optionsContainer.style.display === 'block')){
        arrowIcon.classList.remove('fa-angle-down');
        arrowIcon.classList.add('fa-angle-up');
      }
      else{
        arrowIcon.classList.remove('fa-angle-up');
        arrowIcon.classList.add('fa-angle-down');
      }
    });
  
    options.forEach(option => {
      option.addEventListener('click', function() {
        inputField.value = option.textContent;
        optionsContainer.style.display = 'none';
        arrowIcon.classList.remove('fa-angle-up');
        arrowIcon.classList.add('fa-angle-down');
      });
    });
  });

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