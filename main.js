document.addEventListener('DOMContentLoaded', function(){
  const toggle = document.getElementById('sidebarToggle');
  const sidebar = document.getElementById('sidebar');
  if(toggle && sidebar){
    toggle.addEventListener('click', function(){
      if(sidebar.style.display === 'block'){
        sidebar.style.display = '';
      } else {
        sidebar.style.display = 'block';
      }
    });
  }

  // optional: close sidebar on click outside (mobile)
  document.addEventListener('click', function(e){
    if(window.innerWidth <= 900){
      if(sidebar && !sidebar.contains(e.target) && !toggle.contains(e.target)){
        sidebar.style.display = '';
      }
    }
  });
});
