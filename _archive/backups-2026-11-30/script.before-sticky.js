$(document).ready(function() {

  // Owl Carousel: every carousel on the site, including the TripAdvisor reviews
  $(".owl-carousel").owlCarousel({
    items: 1,
    loop: true,
    margin: 10,
    nav: true,
    autoplay: true,
    autoplayTimeout: 3000,
    autoplayHoverPause: true
  });

  // Mobile menu toggle (open and close buttons)
  $("#open, #close").click(function() {
    $("#dropdown-menu").toggleClass("show");
    return false;
  });

});
