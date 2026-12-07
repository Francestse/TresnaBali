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

  // Header: becomes a solid bar with a smaller logo once the page is scrolled (it stays fixed at the top of every page)
  var $header = $("header");
  function updateHeader() {
    $header.toggleClass("scrolled", $(window).scrollTop() > 40 || $("body").hasClass("solid-header")); // CHANGED: pages with the solid-header setting always show the solid bar
  }
  $(window).on("scroll", updateHeader);
  updateHeader();

  // Phone menu: close it when a section link is chosen, so the page is visible again
  $("#dropdown-menu a").not("#close").click(function() {
    $("#dropdown-menu").removeClass("show");
  });

  // Mobile menu toggle (open and close buttons)
  $("#open, #close").click(function() {
    $("#dropdown-menu").toggleClass("show");
    return false;
  });

});
