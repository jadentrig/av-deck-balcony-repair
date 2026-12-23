(function () {
  var form = document.querySelector("[data-estimate-form]");
  if (!form) return;
  var out = document.querySelector("[data-estimate-result]");

  var bands = {
    boards: { low: 1000, high: 2500, label: "board replacement" },
    railings: { low: 1200, high: 3200, label: "railing or stair repair" },
    structural: { low: 2500, high: 5000, label: "structural repair" },
    composite: { low: 1400, high: 3400, label: "composite deck repair" },
    balcony: { low: 1800, high: 5000, label: "balcony repair" }
  };

  var sizeFactor = { small: 0.85, medium: 1, large: 1.25 };
  var extentFactor = { localized: 0.9, moderate: 1, widespread: 1.2 };

  function money(n) {
    return "$" + Math.round(n / 50) * 50;
  }

  function update() {
    var type = form.repairType.value;
    var size = form.size.value;
    var extent = form.extent.value;
    var band = bands[type] || bands.boards;
    var factor = (sizeFactor[size] || 1) * (extentFactor[extent] || 1);
    var low = band.low * factor;
    var high = band.high * factor;
    if (type === "boards") {
      low = Math.max(1000, Math.min(low, 2500));
      high = Math.max(low + 400, Math.min(Math.max(high, 1600), 3200));
      if (size === "small" && extent === "localized") {
        low = 1000;
        high = 1800;
      }
      if (size === "medium" && extent === "moderate") {
        low = 1400;
        high = 2500;
      }
      if (size === "large" || extent === "widespread") {
        low = Math.max(low, 1800);
        high = Math.max(high, 2500);
      }
    }
    if (type === "structural") {
      low = Math.max(2500, Math.min(low, 4200));
      high = Math.max(low + 700, Math.min(Math.max(high, 3500), 6500));
      if (size === "small" && extent === "localized") {
        low = 2500;
        high = 3800;
      }
      if (size === "medium") {
        low = 2800;
        high = 5000;
      }
      if (size === "large" || extent === "widespread") {
        low = 3500;
        high = 6500;
      }
    }
    out.innerHTML =
      "<strong>" +
      money(low) +
      " – " +
      money(high) +
      "</strong>" +
      "<p>Planning range for " +
      band.label +
      " in Palmdale or Lancaster. This is not a bid. A contractor still has to see the framing, ledger, and access. Board replacement is commonly published around $1,000–$2,500 and structural repair around $2,500–$5,000; larger or multi-area jobs can land above those bands.</p>";
  }

  form.addEventListener("input", update);
  form.addEventListener("change", update);
  update();
})();
