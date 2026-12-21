// Keep local previews and staging visits out of the production stream.
(() => {
  if (!["sidsresearchcommunity.com", "www.sidsresearchcommunity.com"].includes(location.hostname)) return;

  const id = "G-F0V7BFLSJ0";
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { window.dataLayer.push(arguments); };
  window.gtag("js", new Date());
  window.gtag("config", id);

  const tag = document.createElement("script");
  tag.async = true;
  tag.src = "https://www.googletagmanager.com/gtag/js?id=" + id;
  document.head.appendChild(tag);
})();
