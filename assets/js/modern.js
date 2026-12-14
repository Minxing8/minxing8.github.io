// Scroll-reveal animations and navbar shadow for the modern UI layer.
(function () {
  var root = document.documentElement;

  // Reveal elements as they scroll into view.
  var items = document.querySelectorAll(".reveal");
  if (!root.classList.contains("js-reveal") || !("IntersectionObserver" in window)) {
    items.forEach(function (el) {
      el.classList.add("is-visible");
    });
  } else {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
    );
    items.forEach(function (el) {
      io.observe(el);
    });
    // Never leave content hidden when printing.
    window.addEventListener("beforeprint", function () {
      items.forEach(function (el) {
        el.classList.add("is-visible");
      });
    });
  }

  // Subtle shadow on the navbar once the page is scrolled.
  var nav = document.getElementById("navbar");
  if (nav) {
    var onScroll = function () {
      nav.classList.toggle("scrolled", window.scrollY > 8);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }
})();
