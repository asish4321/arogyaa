import { auth, db } from "./firebase-config.js";
import { onAuthStateChanged, signOut } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";
import { doc, getDoc } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

function getStoredRole() {
    return localStorage.getItem("arogyarole")
        || localStorage.getItem("arogyaRole")
        || localStorage.getItem("arogya-role")
        || "patient";
}

function persistRole(role) {
    localStorage.setItem("arogyarole", role);
    localStorage.setItem("arogyaRole", role);
    localStorage.setItem("arogya-role", role);
}

function loginMarkup() {
    return '<a href="login.html" class="btn btn-primary" data-lang-key="navLogin">Login</a>';
}

function renderLogin(authContainer) {
    const html = loginMarkup();
    if (authContainer.innerHTML.trim() !== html) {
        authContainer.innerHTML = html;
    }
    authContainer.dataset.authNavbarManaged = "1";
    if (typeof window.updateLanguage === "function") {
        window.updateLanguage();
    }
}

function renderUser(authContainer, userName) {
    const safeName = String(userName || "User").replace(/[&<>"']/g, (ch) => (
        { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch]
    ));
    const html = `
        <div class="glass-select-wrapper" style="margin-left:0;">
            <button id="profile-dropdown-btn" class="glass-select" type="button" aria-expanded="false"
                style="display:flex; align-items:center; gap:0.5rem; padding-right:1rem;">
                <i class="fas fa-user-circle" style="font-size:1.2rem; color:var(--primary-lighter);"></i>
                <span style="max-width: 120px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${safeName}</span>
            </button>
            <div id="profile-dropdown-menu" style="position:absolute; top:110%; right:0; background:var(--glass-bg, rgba(0,0,0,0.2)); backdrop-filter:blur(15px); -webkit-backdrop-filter:blur(15px); border:1px solid var(--glass-border, rgba(255,255,255,0.2)); border-radius:10px; min-width:200px; display:none; flex-direction:column; overflow:hidden; box-shadow:0 8px 32px rgba(0,0,0,0.3); z-index:2001;">
                <a href="settings.html" style="color:#fff; text-decoration:none; padding:0.75rem 1rem; display:block;">
                    <i class="fas fa-user-cog" style="width:20px;"></i> My Profile
                </a>
                <button id="logout-btn" type="button" style="width:100%; text-align:left; padding:0.75rem 1rem; background:transparent; border:none; color:#ef4444; cursor:pointer;">
                    <i class="fas fa-sign-out-alt" style="width:20px;"></i> Logout
                </button>
            </div>
        </div>
    `;
    if (authContainer.innerHTML.trim() !== html.trim()) {
        authContainer.innerHTML = html;
    }
    authContainer.dataset.authNavbarManaged = "1";
}

function renderGreeting(userName) {
    renderTopIdentity(userName, "");
}

function renderTopIdentity(userName, photoURL) {
    const isMobile = window.matchMedia("(max-width: 768px)").matches;
    if (!isMobile) {
        clearGreeting();
        return;
    }

    const safeName = String(userName || "User").replace(/[&<>"']/g, (ch) => (
        { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch]
    ));
    const safePhoto = photoURL && String(photoURL).trim() ? String(photoURL) : "https://placehold.co/80x80/0b7a75/ffffff?text=U";
    let badge = document.getElementById("arogya-user-greeting");
    if (!badge) {
        badge = document.createElement("div");
        badge.id = "arogya-user-greeting";
        badge.style.cssText = [
            "position:fixed",
            "top:10px",
            "left:10px",
            "right:10px",
            "z-index:4001",
            "padding:8px 10px",
            "border-radius:14px",
            "background:rgba(0,0,0,0.35)",
            "border:1px solid rgba(255,255,255,0.25)",
            "backdrop-filter:blur(10px)",
            "-webkit-backdrop-filter:blur(10px)",
            "color:#fff",
            "font:600 13px/1.2 Inter, sans-serif",
            "display:flex",
            "align-items:center",
            "justify-content:space-between",
            "gap:10px"
        ].join(";");
        document.body.appendChild(badge);
    }
    badge.innerHTML = `
        <div style="display:flex;align-items:center;gap:8px;min-width:0;">
            <i class="fas fa-heart-pulse" style="color:#90e0ef;"></i>
            <span style="font-weight:700;letter-spacing:.2px;">Arogya</span>
        </div>
        <div style="display:flex;align-items:center;gap:8px;min-width:0;">
            <button id="arogya-mini-logout" type="button" title="Logout" aria-label="Logout"
                style="width:28px;height:28px;border-radius:50%;border:1px solid rgba(255,255,255,.3);background:rgba(10,22,48,.55);color:#ffd4d4;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;flex:0 0 auto;">
                <i class="fas fa-sign-out-alt" style="font-size:11px;"></i>
            </button>
            <span style="max-width:45vw;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">Hi, ${safeName}</span>
            <a href="settings.html" aria-label="Open profile" title="Open profile" style="display:inline-flex;align-items:center;justify-content:center;">
                <img src="${safePhoto}" alt="Profile" style="width:34px;height:34px;border-radius:50%;object-fit:cover;border:2px solid rgba(144,224,239,.85);box-shadow:0 0 0 2px rgba(11,122,117,.3);">
            </a>
        </div>
    `;

    const miniLogoutBtn = badge.querySelector("#arogya-mini-logout");
    if (miniLogoutBtn && miniLogoutBtn.dataset.bound !== "1") {
        miniLogoutBtn.dataset.bound = "1";
        miniLogoutBtn.addEventListener("click", async () => {
            try {
                await signOut(auth);
                sessionStorage.removeItem("arogya-auth");
                localStorage.removeItem("arogya-auth");
                window.location.href = "login.html";
            } catch (err) {
                console.error("Logout failed", err);
            }
        });
    }
}

function clearGreeting() {
    const badge = document.getElementById("arogya-user-greeting");
    if (badge) badge.remove();
}

document.addEventListener("DOMContentLoaded", () => {
    const authContainer = document.getElementById("auth-container");
    if (!authContainer) return;
    let isRendering = false;
    let currentUserName = "";
    let currentUserPhoto = "";
    let hasUser = false;

    function enforceNavbar() {
        if (isRendering) return;
        isRendering = true;

        // If another page script already rendered a profile UI, don't overwrite it.
        const hasExternalProfileUI = !!authContainer.querySelector("#profile-dropdown-btn, #profile-dropdown-menu, #logout-btn")
            && authContainer.dataset.authNavbarManaged !== "1";

        if (hasUser) {
            if (!hasExternalProfileUI) {
                renderUser(authContainer, currentUserName || "User");
            }
            bindProfileMenu(authContainer);
            renderTopIdentity(currentUserName || "User", currentUserPhoto || "");
        } else {
            const hasLoginLink = !!authContainer.querySelector('a[href="login.html"]');
            if (!hasLoginLink || authContainer.dataset.authNavbarManaged === "1") {
                renderLogin(authContainer);
            }
            clearGreeting();
        }
        isRendering = false;
    }

    function bindProfileMenu(container) {
        const btn = container.querySelector("#profile-dropdown-btn");
        const menu = container.querySelector("#profile-dropdown-menu");
        const logoutBtn = container.querySelector("#logout-btn");
        if (!btn || !menu || btn.dataset.bound === "1") return;

        btn.dataset.bound = "1";

        btn.addEventListener("click", (e) => {
            e.preventDefault();
            const isOpen = menu.style.display === "flex";
            menu.style.display = isOpen ? "none" : "flex";
            btn.setAttribute("aria-expanded", isOpen ? "false" : "true");
        });

        document.addEventListener("click", (e) => {
            if (!container.contains(e.target)) {
                menu.style.display = "none";
                btn.setAttribute("aria-expanded", "false");
            }
        });

        if (logoutBtn) {
            logoutBtn.addEventListener("click", async () => {
                try {
                    await signOut(auth);
                    sessionStorage.removeItem("arogya-auth");
                    localStorage.removeItem("arogya-auth");
                    window.location.href = "index.html";
                } catch (err) {
                    console.error("Logout failed", err);
                }
            });
        }
    }

    onAuthStateChanged(auth, async (user) => {
        const page = (window.location.pathname.split("/").pop() || "").toLowerCase();
        if (!user) {
            sessionStorage.removeItem("arogya-auth");
            localStorage.removeItem("arogya-auth");
            if (page !== "login.html") {
                window.location.replace("login.html");
                return;
            }
            hasUser = false;
            currentUserName = "";
            enforceNavbar();
            return;
        }

        let userName = user.displayName || "User";
        let userPhoto = user.photoURL || "";
        let role = getStoredRole();

        try {
            const userDoc = await getDoc(doc(db, "users", user.uid));
            if (userDoc.exists()) {
                const data = userDoc.data();
                userName = data.name || userName;
                userPhoto = data.photoURL || userPhoto;
                role = data.role || role;
            }
        } catch (e) {
            console.warn("Fetch user error", e);
        }

        persistRole(role);
        sessionStorage.setItem("arogya-auth", "1");
        localStorage.setItem("arogya-auth", "1");
        if (document.body) {
            document.body.setAttribute("data-role", role);
        }
        hasUser = true;
        currentUserName = userName;
        currentUserPhoto = userPhoto;
        enforceNavbar();
    });

    window.addEventListener("resize", () => {
        if (hasUser) {
            renderTopIdentity(currentUserName || "User", currentUserPhoto || "");
        } else {
            clearGreeting();
        }
    });
});
