/* Core UI behavior: sticky header, AOS init, animated stats counters, quote modal */
const KEY_EXPORT_COUNTRIES = [
  "India",
  "Philippines",
  "United Arab Emirates",
  "Kenya",
  "Nigeria",
  "Vietnam",
  "Peru",
  "Saudi Arabia",
  "Sri Lanka",
  "Bangladesh",
  "Nepal",
  "South Africa",
];

const ALL_WORLD_COUNTRIES = [
  "Afghanistan", "Albania", "Algeria", "Andorra", "Angola", "Antigua and Barbuda",
  "Argentina", "Armenia", "Australia", "Austria", "Azerbaijan", "Bahamas", "Bahrain",
  "Bangladesh", "Barbados", "Belarus", "Belgium", "Belize", "Benin", "Bhutan",
  "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil", "Brunei", "Bulgaria",
  "Burkina Faso", "Burundi", "Cabo Verde", "Cambodia", "Cameroon", "Canada",
  "Central African Republic", "Chad", "Chile", "China", "Colombia", "Comoros",
  "Congo", "Costa Rica", "Croatia", "Cuba", "Cyprus", "Czech Republic",
  "Democratic Republic of the Congo", "Denmark", "Djibouti", "Dominica",
  "Dominican Republic", "Ecuador", "Egypt", "El Salvador", "Equatorial Guinea",
  "Eritrea", "Estonia", "Eswatini", "Ethiopia", "Fiji", "Finland", "France",
  "Gabon", "Gambia", "Georgia", "Germany", "Ghana", "Greece", "Grenada",
  "Guatemala", "Guinea", "Guinea-Bissau", "Guyana", "Haiti", "Honduras",
  "Hong Kong", "Hungary", "Iceland", "India", "Indonesia", "Iran", "Iraq",
  "Ireland", "Israel", "Italy", "Ivory Coast", "Jamaica", "Japan", "Jordan",
  "Kazakhstan", "Kenya", "Kiribati", "Kuwait", "Kyrgyzstan", "Laos", "Latvia",
  "Lebanon", "Lesotho", "Liberia", "Libya", "Liechtenstein", "Lithuania",
  "Luxembourg", "Madagascar", "Malawi", "Malaysia", "Maldives", "Mali", "Malta",
  "Marshall Islands", "Mauritania", "Mauritius", "Mexico", "Micronesia",
  "Moldova", "Monaco", "Mongolia", "Montenegro", "Morocco", "Mozambique",
  "Myanmar", "Namibia", "Nauru", "Nepal", "Netherlands", "New Zealand",
  "Nicaragua", "Niger", "Nigeria", "North Macedonia", "Norway", "Oman",
  "Pakistan", "Palau", "Panama", "Papua New Guinea", "Paraguay", "Peru",
  "Philippines", "Poland", "Portugal", "Qatar", "Romania", "Russia", "Rwanda",
  "Saint Kitts and Nevis", "Saint Lucia", "Saint Vincent and the Grenadines",
  "Samoa", "San Marino", "Sao Tome and Principe", "Saudi Arabia", "Senegal",
  "Serbia", "Seychelles", "Sierra Leone", "Singapore", "Slovakia", "Slovenia",
  "Solomon Islands", "Somalia", "South Africa", "South Korea", "South Sudan",
  "Spain", "Sri Lanka", "Sudan", "Suriname", "Sweden", "Switzerland", "Syria",
  "Taiwan", "Tajikistan", "Tanzania", "Thailand", "Timor-Leste", "Togo",
  "Tonga", "Trinidad and Tobago", "Tunisia", "Turkey", "Turkmenistan", "Tuvalu",
  "Uganda", "Ukraine", "United Arab Emirates", "United Kingdom", "United States",
  "Uruguay", "Uzbekistan", "Vanuatu", "Vatican City", "Venezuela", "Vietnam",
  "Yemen", "Zambia", "Zimbabwe",
];

const COUNTRY_PREFILL_ALIASES = {
  uae: "United Arab Emirates",
  "u.a.e": "United Arab Emirates",
  usa: "United States",
  "u.s.a": "United States",
  us: "United States",
  uk: "United Kingdom",
  "u.k": "United Kingdom",
};

const COUNTRY_DIAL_CODES = {
  Afghanistan: "+93", Albania: "+355", Algeria: "+213", Andorra: "+376", Angola: "+244",
  "Antigua and Barbuda": "+1-268", Argentina: "+54", Armenia: "+374", Australia: "+61",
  Austria: "+43", Azerbaijan: "+994", Bahamas: "+1-242", Bahrain: "+973", Bangladesh: "+880",
  Barbados: "+1-246", Belarus: "+375", Belgium: "+32", Belize: "+501", Benin: "+229",
  Bhutan: "+975", Bolivia: "+591", "Bosnia and Herzegovina": "+387", Botswana: "+267",
  Brazil: "+55", Brunei: "+673", Bulgaria: "+359", "Burkina Faso": "+226", Burundi: "+257",
  "Cabo Verde": "+238", Cambodia: "+855", Cameroon: "+237", Canada: "+1",
  "Central African Republic": "+236", Chad: "+235", Chile: "+56", China: "+86",
  Colombia: "+57", Comoros: "+269", Congo: "+242", "Costa Rica": "+506", Croatia: "+385",
  Cuba: "+53", Cyprus: "+357", "Czech Republic": "+420",
  "Democratic Republic of the Congo": "+243", Denmark: "+45", Djibouti: "+253",
  Dominica: "+1-767", "Dominican Republic": "+1-809", Ecuador: "+593", Egypt: "+20",
  "El Salvador": "+503", "Equatorial Guinea": "+240", Eritrea: "+291", Estonia: "+372",
  Eswatini: "+268", Ethiopia: "+251", Fiji: "+679", Finland: "+358", France: "+33",
  Gabon: "+241", Gambia: "+220", Georgia: "+995", Germany: "+49", Ghana: "+233",
  Greece: "+30", Grenada: "+1-473", Guatemala: "+502", Guinea: "+224",
  "Guinea-Bissau": "+245", Guyana: "+592", Haiti: "+509", Honduras: "+504",
  "Hong Kong": "+852", Hungary: "+36", Iceland: "+354", India: "+91", Indonesia: "+62",
  Iran: "+98", Iraq: "+964", Ireland: "+353", Israel: "+972", Italy: "+39",
  "Ivory Coast": "+225", Jamaica: "+1-876", Japan: "+81", Jordan: "+962",
  Kazakhstan: "+7", Kenya: "+254", Kiribati: "+686", Kuwait: "+965", Kyrgyzstan: "+996",
  Laos: "+856", Latvia: "+371", Lebanon: "+961", Lesotho: "+266", Liberia: "+231",
  Libya: "+218", Liechtenstein: "+423", Lithuania: "+370", Luxembourg: "+352",
  Madagascar: "+261", Malawi: "+265", Malaysia: "+60", Maldives: "+960", Mali: "+223",
  Malta: "+356", "Marshall Islands": "+692", Mauritania: "+222", Mauritius: "+230",
  Mexico: "+52", Micronesia: "+691", Moldova: "+373", Monaco: "+377", Mongolia: "+976",
  Montenegro: "+382", Morocco: "+212", Mozambique: "+258", Myanmar: "+95", Namibia: "+264",
  Nauru: "+674", Nepal: "+977", Netherlands: "+31", "New Zealand": "+64",
  Nicaragua: "+505", Niger: "+227", Nigeria: "+234", "North Macedonia": "+389",
  Norway: "+47", Oman: "+968", Pakistan: "+92", Palau: "+680", Panama: "+507",
  "Papua New Guinea": "+675", Paraguay: "+595", Peru: "+51", Philippines: "+63",
  Poland: "+48", Portugal: "+351", Qatar: "+974", Romania: "+40", Russia: "+7",
  Rwanda: "+250", "Saint Kitts and Nevis": "+1-869", "Saint Lucia": "+1-758",
  "Saint Vincent and the Grenadines": "+1-784", Samoa: "+685", "San Marino": "+378",
  "Sao Tome and Principe": "+239", "Saudi Arabia": "+966", Senegal: "+221",
  Serbia: "+381", Seychelles: "+248", "Sierra Leone": "+232", Singapore: "+65",
  Slovakia: "+421", Slovenia: "+386", "Solomon Islands": "+677", Somalia: "+252",
  "South Africa": "+27", "South Korea": "+82", "South Sudan": "+211", Spain: "+34",
  "Sri Lanka": "+94", Sudan: "+249", Suriname: "+597", Sweden: "+46", Switzerland: "+41",
  Syria: "+963", Taiwan: "+886", Tajikistan: "+992", Tanzania: "+255", Thailand: "+66",
  "Timor-Leste": "+670", Togo: "+228", Tonga: "+676", "Trinidad and Tobago": "+1-868",
  Tunisia: "+216", Turkey: "+90", Turkmenistan: "+993", Tuvalu: "+688", Uganda: "+256",
  Ukraine: "+380", "United Arab Emirates": "+971", "United Kingdom": "+44",
  "United States": "+1", Uruguay: "+598", Uzbekistan: "+998", Vanuatu: "+678",
  "Vatican City": "+379", Venezuela: "+58", Vietnam: "+84", Yemen: "+967",
  Zambia: "+260", Zimbabwe: "+263",
};

function syncPhoneDialCodeForForm(form, countryName) {
  if (!form) return;
  const addon = form.querySelector(".js-phone-code-addon");
  const hiddenInput = form.querySelector(".js-phone-code-input");
  const code = COUNTRY_DIAL_CODES[countryName] || "";
  if (addon) addon.textContent = code || "+Code";
  if (hiddenInput) hiddenInput.value = code ? `+${code.replace(/\D/g, "")}` : "";
}

function resolveExactCountry(value) {
  const raw = String(value || "").trim();
  if (!raw) return "";
  const lower = raw.toLowerCase();
  return (
    COUNTRY_PREFILL_ALIASES[lower] ||
    ALL_WORLD_COUNTRIES.find((c) => c.toLowerCase() === lower) ||
    ""
  );
}

function initCountrySelects() {
  const inputs = document.querySelectorAll(".js-country-select");
  if (!inputs.length) return;

  inputs.forEach((input) => {
    const wrapper = input.closest(".ng-country-combobox");
    const menu = wrapper?.querySelector(".ng-country-menu");
    const toggleBtn = wrapper?.querySelector(".js-country-toggle");
    const parentForm = input.closest("form");
    const prefill = (input.dataset.prefill || "").trim();
    let activeIdx = -1;

    const getMatches = (query) => {
      const q = String(query || "").trim().toLowerCase();
      if (!q) {
        return {
          featured: KEY_EXPORT_COUNTRIES,
          others: ALL_WORLD_COUNTRIES.filter((c) => !KEY_EXPORT_COUNTRIES.includes(c)),
        };
      }
      const aliasTarget = COUNTRY_PREFILL_ALIASES[q];
      let matched = ALL_WORLD_COUNTRIES.filter((c) => c.toLowerCase().startsWith(q));
      if (aliasTarget && !matched.includes(aliasTarget)) {
        matched.unshift(aliasTarget);
      }
      if (!matched.length) {
        matched = ALL_WORLD_COUNTRIES.filter((c) => c.toLowerCase().includes(q));
      }
      return {
        featured: matched.filter((c) => KEY_EXPORT_COUNTRIES.includes(c)),
        others: matched.filter((c) => !KEY_EXPORT_COUNTRIES.includes(c)),
      };
    };

    const selectCountry = (countryName) => {
      input.value = countryName;
      input.setCustomValidity("");
      syncPhoneDialCodeForForm(parentForm, countryName);
      closeMenu();
    };

    const closeMenu = () => {
      if (menu) menu.classList.add("d-none");
      activeIdx = -1;
    };

    const highlightOption = (options) => {
      options.forEach((btn, idx) => btn.classList.toggle("active", idx === activeIdx));
      if (activeIdx >= 0 && options[activeIdx]) {
        options[activeIdx].scrollIntoView({ block: "nearest" });
      }
    };

    const renderMenu = (filterText) => {
      if (!menu) return;
      const { featured, others } = getMatches(filterText);
      const total = featured.length + others.length;
      if (!total) {
        menu.innerHTML = '<div class="px-3 py-2 small text-muted">No matching country found.</div>';
        menu.classList.remove("d-none");
        activeIdx = -1;
        return;
      }

      const renderGroup = (label, list) =>
        list.length
          ? `<div class="ng-country-group-label">${escapeHtml(label)}</div>` +
            list
              .map((c) => {
                const code = COUNTRY_DIAL_CODES[c] || "";
                const activeCls = input.value === c ? " active" : "";
                return `<button type="button" class="ng-country-option${activeCls}" data-country="${escapeHtml(c)}"><span>${escapeHtml(c)}</span><span class="ng-country-code-pill">${escapeHtml(code)}</span></button>`;
              })
              .join("")
          : "";

      menu.innerHTML =
        renderGroup("Key Domestic & Export Markets", featured) +
        renderGroup(featured.length ? "All Countries" : "Matching Countries", others);
      menu.classList.remove("d-none");
      activeIdx = -1;
    };

    const syncValidity = () => {
      const exact = resolveExactCountry(input.value);
      if (exact) {
        if (input.value !== exact) input.value = exact;
        input.setCustomValidity("");
        syncPhoneDialCodeForForm(parentForm, exact);
      } else if (input.value.trim()) {
        input.setCustomValidity("Please select a valid country from the list.");
        syncPhoneDialCodeForForm(parentForm, "");
      } else {
        input.setCustomValidity("");
        syncPhoneDialCodeForForm(parentForm, "");
      }
    };

    if (prefill) {
      const initialCountry = resolveExactCountry(prefill) || prefill;
      input.value = initialCountry;
      syncPhoneDialCodeForForm(parentForm, initialCountry);
    } else {
      syncPhoneDialCodeForForm(parentForm, "");
    }

    input.addEventListener("focus", () => renderMenu(input.value));
    input.addEventListener("input", () => {
      renderMenu(input.value);
      const exact = resolveExactCountry(input.value);
      if (exact) {
        input.setCustomValidity("");
        syncPhoneDialCodeForForm(parentForm, exact);
      } else {
        syncPhoneDialCodeForForm(parentForm, "");
        input.setCustomValidity(
          input.value.trim() ? "Please select a valid country from the list." : ""
        );
      }
    });

    input.addEventListener("keydown", (e) => {
      if (!menu) return;
      const options = Array.from(menu.querySelectorAll(".ng-country-option"));
      if (e.key === "ArrowDown") {
        e.preventDefault();
        if (menu.classList.contains("d-none")) renderMenu(input.value);
        const list = Array.from(menu.querySelectorAll(".ng-country-option"));
        if (list.length) {
          activeIdx = (activeIdx + 1) % list.length;
          highlightOption(list);
        }
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        if (options.length) {
          activeIdx = activeIdx <= 0 ? options.length - 1 : activeIdx - 1;
          highlightOption(options);
        }
      } else if (e.key === "Enter" && !menu.classList.contains("d-none")) {
        e.preventDefault();
        const chosen = options[activeIdx >= 0 ? activeIdx : 0];
        if (chosen?.dataset.country) selectCountry(chosen.dataset.country);
      } else if (e.key === "Escape") {
        closeMenu();
      }
    });

    input.addEventListener("blur", () => {
      setTimeout(() => {
        syncValidity();
        closeMenu();
      }, 150);
    });

    toggleBtn?.addEventListener("mousedown", (e) => {
      e.preventDefault();
      if (!menu) return;
      if (menu.classList.contains("d-none")) {
        input.focus();
        renderMenu("");
      } else {
        closeMenu();
      }
    });

    menu?.addEventListener("mousedown", (e) => {
      const btn = e.target.closest(".ng-country-option");
      if (btn?.dataset.country) {
        e.preventDefault();
        selectCountry(btn.dataset.country);
      }
    });

    document.addEventListener("click", (e) => {
      if (wrapper && !wrapper.contains(e.target)) closeMenu();
    });
  });
}

function initPhoneInputs() {
  document.querySelectorAll(".js-phone-10digit").forEach((input) => {
    const syncValidity = () => {
      const digits = input.value.replace(/\D/g, "").slice(0, 10);
      if (input.value !== digits) input.value = digits;
      if (digits.length > 0 && digits.length !== 10) {
        input.setCustomValidity("Please enter a valid 10-digit phone number.");
      } else {
        input.setCustomValidity("");
      }
    };
    input.addEventListener("input", syncValidity);
    input.addEventListener("blur", syncValidity);
  });
}

function initPartnerWizard(wizard) {
  const form = wizard?.querySelector("form");
  if (!wizard || !form) return null;

  const steps = Array.from(wizard.querySelectorAll(".cw-step"));
  const stepPills = Array.from(wizard.querySelectorAll(".ng-step-pill"));
  const isModal = wizard.classList.contains("ng-wizard-in-modal");

  const state = {
    services: [],
    categories: [],
    packaging: [],
    markets: [],
  };

  const count1 = wizard.querySelector(".js-cw-count-1");
  const count2 = wizard.querySelector(".js-cw-count-2");
  const count3 = wizard.querySelector(".js-cw-count-3");
  const customProdEl = wizard.querySelector(".js-cw-custom-product");
  const hiddenSvcEl = wizard.querySelector(".js-cw-hidden-service");
  const hiddenProdEl = wizard.querySelector(".js-cw-hidden-product");
  const msgBoxEl = wizard.querySelector(".js-cw-message-box");
  const chipsEl = wizard.querySelector(".js-cw-summary-chips");
  const topFb = wizard.querySelector(".js-cw-top-feedback");
  const formFb = wizard.querySelector(".js-cw-form-feedback");
  const waBtn = wizard.querySelector(".js-cw-whatsapp-btn");

  wizard.querySelectorAll(".cw-svc-opt.selected").forEach((b) => {
    if (b.dataset.value && !state.services.includes(b.dataset.value)) {
      state.services.push(b.dataset.value);
    }
  });

  function updateCounters() {
    if (count1) count1.textContent = `${state.services.length} selected`;
    if (count2) count2.textContent = `${state.categories.length} selected`;
    if (count3) count3.textContent = `${state.packaging.length + state.markets.length} selected`;
  }

  function toggleCard(btn) {
    btn.classList.toggle("selected");
    const val = btn.dataset.value || "";
    if (!val) return;

    let key = "services";
    if (btn.classList.contains("cw-cat-opt")) key = "categories";
    else if (btn.classList.contains("cw-pack-opt")) key = "packaging";
    else if (btn.classList.contains("cw-mkt-opt")) key = "markets";

    if (btn.classList.contains("selected")) {
      if (!state[key].includes(val)) state[key].push(val);
    } else {
      state[key] = state[key].filter((item) => item !== val);
    }
    updateCounters();
  }

  function syncFinalSummary() {
    const customProd = (customProdEl?.value || "").trim();
    const svcText = state.services.join(", ");
    const prodParts = [...state.categories];
    if (customProd && !prodParts.includes(customProd)) prodParts.push(customProd);
    const prodText = prodParts.join(", ");

    if (hiddenSvcEl) {
      if (svcText) hiddenSvcEl.value = svcText;
    }
    if (hiddenProdEl && prodText) {
      hiddenProdEl.value = prodText;
    }

    const allChips = [...state.services, ...prodParts, ...state.packaging, ...state.markets];
    if (chipsEl) {
      chipsEl.innerHTML = allChips.length
        ? allChips
            .map(
              (c) =>
                `<span class="badge bg-navy text-white px-3 py-2 rounded-pill"><i class="bi bi-check-circle-fill text-gold me-1"></i>${escapeHtml(c)}</span>`
            )
            .join("")
        : '<span class="badge bg-light text-navy border px-3 py-2 rounded-pill">General Manufacturing Enquiry</span>';
    }

    if (msgBoxEl && !msgBoxEl.dataset.userEdited) {
      const lines = [];
      if (svcText) lines.push(`Partnership Model: ${svcText}`);
      if (prodText) lines.push(`Products / Dosage Forms: ${prodText}`);
      if (state.packaging.length) lines.push(`Packaging: ${state.packaging.join(", ")}`);
      if (state.markets.length) lines.push(`Target Market: ${state.markets.join(", ")}`);
      if (lines.length) msgBoxEl.value = lines.join(" | ");
    }
  }

  function goToStep(stepNum) {
    const step = Math.min(Math.max(parseInt(stepNum, 10) || 1, 1), 4);
    steps.forEach((el) => el.classList.toggle("d-none", parseInt(el.dataset.step, 10) !== step));
    stepPills.forEach((pill) => {
      const target = parseInt(pill.dataset.gotoStep, 10);
      pill.classList.toggle("current", target === step);
      pill.classList.toggle("done", target < step);
    });
    if (step === 4) syncFinalSummary();
    if (isModal) {
      const modalBody = wizard.closest(".modal-body");
      if (modalBody) modalBody.scrollTop = 0;
    }
  }

  function resetWizardToStep1({ clearFeedback = false, scroll = !isModal } = {}) {
    state.services = [];
    state.categories = [];
    state.packaging = [];
    state.markets = [];
    wizard.querySelectorAll(".ng-option-card.selected").forEach((c) => c.classList.remove("selected"));
    if (customProdEl) customProdEl.value = "";
    if (hiddenSvcEl) hiddenSvcEl.value = "";
    if (hiddenProdEl) hiddenProdEl.value = "";
    if (msgBoxEl) {
      msgBoxEl.value = "";
      delete msgBoxEl.dataset.userEdited;
    }
    if (chipsEl) chipsEl.innerHTML = "";
    if (clearFeedback) {
      if (topFb) topFb.innerHTML = "";
      if (formFb) formFb.innerHTML = "";
    }
    form.reset();
    form.classList.remove("was-validated");
    syncPhoneDialCodeForForm(form, "");
    updateCounters();
    goToStep(1);
    if (scroll) {
      wizard.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  function applyPrefill({ service = "", product = "" } = {}) {
    const cleanSvc = String(service || "").trim();
    const cleanProd = String(product || "").trim();
    if (cleanSvc) {
      let matched = false;
      wizard.querySelectorAll(".cw-svc-opt").forEach((btn) => {
        if ((btn.dataset.value || "").toLowerCase() === cleanSvc.toLowerCase()) {
          btn.classList.add("selected");
          if (!state.services.includes(btn.dataset.value)) {
            state.services.push(btn.dataset.value);
          }
          matched = true;
        }
      });
      if (hiddenSvcEl) hiddenSvcEl.value = matched ? state.services.join(", ") : cleanSvc;
    }
    if (cleanProd) {
      if (customProdEl) customProdEl.value = cleanProd;
      if (hiddenProdEl) hiddenProdEl.value = cleanProd;
    }
    updateCounters();
  }

  wizard.addEventListener("click", (e) => {
    const optionBtn = e.target.closest(".ng-option-card");
    if (optionBtn) {
      e.preventDefault();
      toggleCard(optionBtn);
      return;
    }

    const navTarget = e.target.closest("[data-goto-step]");
    if (navTarget) {
      e.preventDefault();
      goToStep(navTarget.dataset.gotoStep);
    }
  });

  msgBoxEl?.addEventListener("input", (e) => {
    e.target.dataset.userEdited = "true";
  });

  wizard.addEventListener("keydown", (e) => {
    if (e.key !== "Enter") return;
    const stepEl = e.target.closest(".cw-step");
    if (!stepEl || stepEl.dataset.step === "4" || e.target.tagName === "TEXTAREA") return;
    if (e.target.closest(".ng-country-combobox")) return;
    e.preventDefault();
    const curStep = parseInt(stepEl.dataset.step || "1", 10);
    if (curStep < 4) goToStep(curStep + 1);
  });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (topFb) topFb.innerHTML = "";
    const ok = await submitEnquiryForm(form, formFb);
    if (ok) {
      const savedFbHtml = formFb ? formFb.innerHTML : "";
      resetWizardToStep1({ clearFeedback: false, scroll: !isModal });
      if (topFb && savedFbHtml) {
        topFb.innerHTML = savedFbHtml;
      }
      if (formFb) formFb.innerHTML = "";
    }
  });

  waBtn?.addEventListener("click", () => {
    syncFinalSummary();
    const fd = new FormData(form);
    const name = fd.get("full_name") || "";
    const company = fd.get("company_name") || "";
    const country = fd.get("country") || "";
    const dialCode = (fd.get("phone_country_code") || "").trim();
    const rawPhone = (fd.get("phone") || "").trim();
    const fullPhone = rawPhone ? (dialCode ? `${dialCode} ${rawPhone}` : rawPhone) : "";
    const product = fd.get("product_interested") || "";
    const service = fd.get("service_required") || "";
    const msg = fd.get("message") || "";
    const number = waBtn.dataset.whatsapp || "919016209471";

    const text = [
      "Hello Glovus Nutrasoft LLP Team,",
      name ? `Name: ${name}` : "",
      company ? `Company: ${company}` : "",
      country ? `Country: ${country}` : "",
      fullPhone ? `Phone: ${fullPhone}` : "",
      product ? `Product Interested: ${product}` : "",
      service ? `Manufacturing Service: ${service}` : "",
      msg ? `Enquiry: ${msg}` : "I would like to discuss a manufacturing partnership.",
    ]
      .filter(Boolean)
      .join("\n");

    window.open(
      `https://wa.me/${number}?text=${encodeURIComponent(text)}`,
      "_blank",
      "noopener"
    );
  });

  updateCounters();
  const api = { goToStep, resetWizardToStep1, applyPrefill };
  wizard._partnerWizard = api;
  return api;
}

document.addEventListener("DOMContentLoaded", () => {
  initCountrySelects();
  initPhoneInputs();
  document.querySelectorAll(".ng-wizard-card").forEach((wizard) => initPartnerWizard(wizard));

  const heroVideo = document.getElementById("heroBgVideo");
  if (heroVideo) {
    const muteBtn = document.getElementById("heroVideoMuteBtn");
    const playBtn = document.getElementById("heroVideoPlayBtn");

    heroVideo.muted = true;
    const playPromise = heroVideo.play();
    if (playPromise && typeof playPromise.catch === "function") {
      playPromise.catch(() => {});
    }

    const syncControls = () => {
      if (muteBtn) {
        muteBtn.innerHTML = heroVideo.muted
          ? '<i class="bi bi-volume-mute-fill"></i><span>Sound Off</span>'
          : '<i class="bi bi-volume-up-fill"></i><span>Sound On</span>';
        muteBtn.setAttribute("aria-label", heroVideo.muted ? "Unmute background video" : "Mute background video");
      }
      if (playBtn) {
        playBtn.innerHTML = heroVideo.paused
          ? '<i class="bi bi-play-fill"></i>'
          : '<i class="bi bi-pause-fill"></i>';
        playBtn.setAttribute("aria-label", heroVideo.paused ? "Play background video" : "Pause background video");
      }
    };

    muteBtn?.addEventListener("click", () => {
      heroVideo.muted = !heroVideo.muted;
      if (!heroVideo.muted && heroVideo.paused) {
        heroVideo.play().catch(() => {});
      }
      syncControls();
    });

    playBtn?.addEventListener("click", () => {
      if (heroVideo.paused) {
        heroVideo.play().catch(() => {});
      } else {
        heroVideo.pause();
      }
      syncControls();
    });

    heroVideo.addEventListener("play", syncControls);
    heroVideo.addEventListener("pause", syncControls);
    syncControls();
  }

  const heroCarouselEl = document.getElementById("heroBannerCarousel");
  if (heroCarouselEl && typeof bootstrap !== "undefined" && bootstrap.Carousel) {
    const heroCarousel = bootstrap.Carousel.getOrCreateInstance(heroCarouselEl, {
      interval: 5000,
      ride: "carousel",
      pause: false,
      wrap: true,
    });
    heroCarousel.cycle();
  }

  if (typeof AOS !== "undefined") {
    AOS.init({
      duration: 650,
      easing: "ease-out-cubic",
      once: true,
      offset: 60,
    });
  }

  // Sticky navbar elevation on scroll
  const navbar = document.querySelector(".gn-navbar");
  if (navbar) {
    const onScroll = () => {
      navbar.classList.toggle("scrolled", window.scrollY > 24);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  // Animated Counters (only run once when visible)
  const counters = document.querySelectorAll("[data-counter]");
  if (counters.length > 0 && "IntersectionObserver" in window) {
    const animateCounter = (el) => {
      const target = parseInt(el.dataset.target || "0", 10);
      const suffix = el.dataset.suffix || "";
      const isYear = el.dataset.year === "true";
      if (isYear) {
        // Year like 2015 counts quickly from 2000 for crisp visual feel
        let current = Math.max(target - 25, 0);
        const step = () => {
          current += 1;
          el.textContent = `${current}${suffix}`;
          if (current < target) requestAnimationFrame(step);
        };
        requestAnimationFrame(step);
        return;
      }

      const duration = 1100;
      const startTime = performance.now();
      const step = (now) => {
        const progress = Math.min((now - startTime) / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        const value = Math.round(eased * target);
        el.textContent = `${value}${suffix}`;
        if (progress < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };

    const observer = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            animateCounter(entry.target);
            obs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.35 }
    );
    counters.forEach((c) => observer.observe(c));
  }

  // Quick Quote Modal interactive wizard pre-fill & fresh reset on open
  const quoteModalEl = document.getElementById("quoteEnquiryModal");
  if (quoteModalEl) {
    quoteModalEl.addEventListener("show.bs.modal", (event) => {
      const trigger = event.relatedTarget;
      const modalWizardEl = quoteModalEl.querySelector(".ng-wizard-card");
      const wizardApi = modalWizardEl?._partnerWizard;
      if (!wizardApi) return;

      wizardApi.resetWizardToStep1({ clearFeedback: true, scroll: false });
      if (trigger) {
        wizardApi.applyPrefill({
          service: trigger.dataset.service || "",
          product: trigger.dataset.product || "",
        });
      }
    });
  }
});

function getCsrfToken() {
  const match = document.cookie.match(/csrftoken=([^;]+)/);
  return match ? decodeURIComponent(match[1]) : "";
}

async function submitEnquiryForm(form, feedbackTarget) {
  const feedbackEl =
    typeof feedbackTarget === "string" ? document.getElementById(feedbackTarget) : feedbackTarget;
  const submitBtn = form.querySelector('button[type="submit"]');
  const originalHtml = submitBtn ? submitBtn.innerHTML : "";

  if (!form.checkValidity()) {
    form.classList.add("was-validated");
    const firstInvalid = form.querySelector(":invalid");
    const wizard = form.closest(".ng-wizard-card");
    const hiddenStep = firstInvalid?.closest(".cw-step.d-none");
    if (hiddenStep?.dataset.step && wizard) {
      wizard
        .querySelector(`.ng-step-pill[data-goto-step="${hiddenStep.dataset.step}"]`)
        ?.click();
    }
    firstInvalid?.focus();
    return false;
  }

  if (submitBtn) {
    submitBtn.disabled = true;
    submitBtn.innerHTML =
      '<span class="spinner-border spinner-border-sm me-2" role="status"></span>Sending Enquiry...';
  }
  if (feedbackEl) feedbackEl.innerHTML = "";

  const formData = new FormData(form);
  const payload = Object.fromEntries(formData.entries());
  const dialCode = (payload.phone_country_code || "").trim();
  delete payload.phone_country_code;
  if (dialCode && payload.phone && !String(payload.phone).startsWith("+")) {
    payload.phone = `${dialCode} ${payload.phone}`;
  }

  try {
    const res = await fetch("/api/enquiries/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": getCsrfToken(),
      },
      body: JSON.stringify(payload),
    });
    const data = await res.json();

    if (!res.ok) {
      const firstFieldErr = data.errors ? Object.values(data.errors).flat()[0] : "";
      const errMsg = firstFieldErr || data.detail || "Unable to submit enquiry. Please check your inputs.";
      if (feedbackEl) {
        feedbackEl.innerHTML = `<div class="alert alert-danger mb-0"><i class="bi bi-exclamation-triangle me-2"></i>${escapeHtml(errMsg)}</div>`;
      }
      return false;
    }

    if (feedbackEl) {
      const waBtn = data.whatsapp_url
        ? `<a href="${data.whatsapp_url}" target="_blank" rel="noopener" class="btn btn-sm btn-success ms-md-3 mt-2 mt-md-0"><i class="bi bi-whatsapp me-1"></i>Continue on WhatsApp</a>`
        : "";
      feedbackEl.innerHTML = `
        <div class="alert alert-success d-flex flex-column flex-md-row align-items-md-center justify-content-between mb-0">
          <div><i class="bi bi-check-circle-fill me-2"></i>${escapeHtml(data.message)}</div>
          ${waBtn}
        </div>`;
    }
    form.reset();
    form.classList.remove("was-validated");
    syncPhoneDialCodeForForm(form, "");
    return true;
  } catch (err) {
    if (feedbackEl) {
      feedbackEl.innerHTML =
        '<div class="alert alert-danger mb-0"><i class="bi bi-wifi-off me-2"></i>Network error while sending your enquiry. Please try again.</div>';
    }
    return false;
  } finally {
    if (submitBtn) {
      submitBtn.disabled = false;
      submitBtn.innerHTML = originalHtml;
    }
  }
}

function escapeHtml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}
