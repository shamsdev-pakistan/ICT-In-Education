const menuButton = document.getElementById("menuButton");
const searchButton = document.getElementById("searchButton");
const menuPanel = document.getElementById("menuPanel");
const searchPanel = document.getElementById("searchPanel");

menuButton?.addEventListener("click", () => {
  menuPanel.style.display = menuPanel.style.display === "block" ? "none" : "block";
  searchPanel.style.display = "none";
});
searchButton?.addEventListener("click", () => {
  searchPanel.style.display = searchPanel.style.display === "block" ? "none" : "block";
  menuPanel.style.display = "none";
});
document.querySelectorAll("[data-share-url]").forEach(button => {
  button.addEventListener("click", async () => {
    const shareData = {title: button.dataset.shareTitle, url: button.dataset.shareUrl};
    try {
      if (navigator.share) await navigator.share(shareData);
      else {
        await navigator.clipboard.writeText(shareData.url);
        alert("Article link copied.");
      }
    } catch (error) {
      // Sharing was cancelled or is unavailable.
    }
  });
});
