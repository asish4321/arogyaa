(function () {
  var NAV_ID = "arogya-mobile-bottom-nav";
  var MOBILE_QUERY = "(max-width: 768px)";
  var MORE_LINKS = [
    { href: "records.html", icon: "fa-file-medical", label: "Records" },
    { href: "pharmacy.html", icon: "fa-pills", label: "Pharmacy" },
    { href: "emergency.html", icon: "fa-ambulance", label: "Emergency" },
    { href: "ambulance-driver.html", icon: "fa-truck-medical", label: "Amb Driver" },
    { href: "ambulance-hospital.html", icon: "fa-hospital", label: "Amb Hospital" },
    { href: "health-dashboard.html", icon: "fa-chart-line", label: "Dashboard" },
    { href: "Telemedicine.html", icon: "fa-user-doctor", label: "Telemedicine" },
    { href: "appointments.html", icon: "fa-calendar-check", label: "Appointments" },
    { href: "contact.html", icon: "fa-envelope", label: "Contact" },
    { href: "about.html", icon: "fa-circle-info", label: "About" }
  ];

  function getPageName() {
    var page = window.location.pathname.split("/").pop().toLowerCase();
    return page || "index.html";
  }

  function getActiveKey(page) {
    if (page === "index.html") return "home";
    if (page === "symptom.html") return "symptom";
    if (page === "donors.html") return "donor";
    for (var i = 0; i < MORE_LINKS.length; i++) {
      if (MORE_LINKS[i].href.toLowerCase() === page) return "more";
    }
    return "more";
  }

  function createMoreLinksHtml(currentPage) {
    var links = [];
    for (var i = 0; i < MORE_LINKS.length; i++) {
      var link = MORE_LINKS[i];
      var isActive = link.href.toLowerCase() === currentPage ? " active" : "";
      links.push(
        '<a href="' + link.href + '" class="more-link' + isActive + '" aria-label="' + link.label + '">' +
          '<i class="fas ' + link.icon + '"></i>' +
          "<span>" + link.label + "</span>" +
        "</a>"
      );
    }
    return links.join("\n");
  }

  function createNav(activeKey) {
    var currentPage = getPageName();
    var nav = document.createElement("nav");
    nav.id = NAV_ID;
    nav.className = "arogya-mobile-bottom-nav";
    nav.setAttribute("aria-label", "Mobile bottom navigation");

    nav.innerHTML = [
      '<a href="index.html" class="nav-item' + (activeKey === "home" ? ' active' : '') + '" aria-label="Home">',
      '  <i class="fas fa-home"></i>',
      '  <span>Home</span>',
      '</a>',
      '<a href="symptom.html" class="nav-item' + (activeKey === "symptom" ? ' active' : '') + '" aria-label="Symptom Checker">',
      '  <i class="fas fa-heartbeat"></i>',
      '  <span>Symptom</span>',
      '</a>',
      '<a href="symptom.html" class="nav-fab" aria-label="AI Assistant">',
      '  <i class="fas fa-microphone"></i>',
      '  <span>AI</span>',
      '</a>',
      '<a href="donors.html" class="nav-item' + (activeKey === "donor" ? ' active' : '') + '" aria-label="Blood Donor">',
      '  <i class="fas fa-tint"></i>',
      '  <span>Donor</span>',
      '</a>',
      '<button type="button" class="nav-item nav-more-toggle' + (activeKey === "more" ? ' active' : '') + '" aria-label="More" aria-expanded="false" aria-controls="arogya-more-menu">',
      '  <i class="fas fa-th-large"></i>',
      '  <span>More</span>',
      '</button>',
      '<div id="arogya-more-menu" class="arogya-more-menu" hidden>',
      createMoreLinksHtml(currentPage),
      "</div>"
    ].join("\n");

    attachMenuInteractions(nav);
    return nav;
  }

  function attachMenuInteractions(nav) {
    var moreToggle = nav.querySelector(".nav-more-toggle");
    var moreMenu = nav.querySelector("#arogya-more-menu");
    if (!moreToggle || !moreMenu) return;

    function closeMoreMenu() {
      moreMenu.hidden = true;
      moreToggle.setAttribute("aria-expanded", "false");
    }

    function toggleMoreMenu() {
      var shouldOpen = moreMenu.hidden;
      moreMenu.hidden = !shouldOpen;
      moreToggle.setAttribute("aria-expanded", shouldOpen ? "true" : "false");
    }

    moreToggle.addEventListener("click", function (event) {
      event.preventDefault();
      toggleMoreMenu();
    });

    moreMenu.addEventListener("click", function (event) {
      var target = event.target.closest("a.more-link");
      if (!target) return;
      window.location.href = target.getAttribute("href");
    });

    document.addEventListener("click", function (event) {
      if (!nav.contains(event.target)) closeMoreMenu();
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeMoreMenu();
    });
  }

  function syncNav() {
    var isMobile = window.matchMedia(MOBILE_QUERY).matches;
    var existing = document.getElementById(NAV_ID);

    if (!isMobile) {
      if (existing) existing.remove();
      document.body.classList.remove("has-mobile-bottom-nav");
      return;
    }

    var activeKey = getActiveKey(getPageName());

    if (!existing) {
      document.body.appendChild(createNav(activeKey));
    }

    document.body.classList.add("has-mobile-bottom-nav");
  }

  document.addEventListener("DOMContentLoaded", function () {
    syncNav();
    window.addEventListener("resize", syncNav);
    window.addEventListener("orientationchange", syncNav);
  });
})();
