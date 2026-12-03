// Make the theme's announcement banner dismissible, and keep the sticky sidebars
// within the window while the banner takes room at the top of the page.
//
// The dismissal is remembered per announcement (see `announcement_id` in conf.py),
// so that a new announcement shows up even if an older one was dismissed. Pages
// hide a dismissed banner before rendering thanks to the inline script in conf.py.

const ANNOUNCEMENT_STORAGE_KEY = "hg-announcement-dismissed";

function updateAnnouncementOffset() {
    const banner = document.querySelector(".bd-header-announcement");
    let offset = 0;
    if (banner != null && banner.offsetParent != null) {
        offset = Math.max(0, banner.getBoundingClientRect().bottom);
    }
    document.documentElement.style.setProperty(
        "--hg-announcement-offset",
        `${offset}px`,
    );
}

function dismissAnnouncement() {
    const id = document.documentElement.dataset.hgAnnouncement;
    try {
        window.localStorage.setItem(ANNOUNCEMENT_STORAGE_KEY, id);
    } catch (_error) {
        // Without storage, the banner only stays hidden on this page.
    }
    document.documentElement.classList.add("hg-announcement-dismissed");
    updateAnnouncementOffset();
}

window.addEventListener("DOMContentLoaded", () => {
    const banner = document.querySelector(".bd-header-announcement");
    if (banner == null) {
        return;
    }
    const button = document.createElement("button");
    button.type = "button";
    button.className = "hg-announcement-close";
    button.setAttribute("aria-label", "Dismiss this announcement");
    button.title = "Dismiss";
    button.textContent = "×";
    button.addEventListener("click", dismissAnnouncement);
    banner.append(button);

    updateAnnouncementOffset();
    window.addEventListener("scroll", updateAnnouncementOffset, { passive: true });
    window.addEventListener("resize", updateAnnouncementOffset);
});
