import GLightbox from 'glightbox';



// Handle background video actions
document.addEventListener('DOMContentLoaded', function() {
  var video = document.getElementById('bg-video');
  video.play(); 

});



// Initialize GLightbox for event images

const lightbox = GLightbox({
    selector: '.event-image'
});


