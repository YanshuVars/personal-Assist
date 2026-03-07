"use client";

import { useEffect, useState } from "react";
import { useRouter, usePathname } from "next/navigation";
import Link from "next/link";
import { useAuth } from "@/context/AuthContext";
import { ProfileProvider, useProfile } from "@/context/ProfileContext";
import styles from "./app-layout.module.css";

function AppLayoutInner({ children }) {
    const { user, loading: authLoading, logout } = useAuth();
    const { profiles, activeProfile, switchProfile, loading: profileLoading, error: profileError, loadProfiles } = useProfile();
    const [showProfileMenu, setShowProfileMenu] = useState(false);
    const router = useRouter();
    const pathname = usePathname();

    useEffect(() => {
        if (!authLoading && !user) {
            router.push("/login");
        }
    }, [user, authLoading, router]);

    useEffect(() => {
        // Only redirect to onboarding if profiles loaded SUCCESSFULLY but are empty
        // Don't redirect if there was an error — that means the API call failed
        if (!authLoading && !profileLoading && user && profiles.length === 0 && !profileError) {
            router.push("/onboarding");
        }
    }, [user, authLoading, profileLoading, profiles, profileError, router]);

    if (authLoading || profileLoading) {
        return (
            <div className={styles.loadingScreen}>
                <div className="spinner spinner-lg" />
                <p>Loading MedicFriend...</p>
            </div>
        );
    }

    // Show retry UI if profiles failed to load
    if (profileError && profiles.length === 0) {
        return (
            <div className={styles.loadingScreen}>
                <p style={{ color: "var(--danger)", marginBottom: 16 }}>Failed to load your profile</p>
                <button className="btn-primary" onClick={loadProfiles}>
                    Retry
                </button>
            </div>
        );
    }

    if (!user) return null;

    const navItems = [
        { path: "/dashboard", label: "Dashboard", icon: "🏠" },
        { path: "/chat", label: "Chat", icon: "💬" },
        { path: "/log", label: "Log Health", icon: "📋" },
        { path: "/doctor", label: "Doctors", icon: "🩺" },
        { path: "/history", label: "History", icon: "📊" },
    ];

    const handleLogout = async () => {
        await logout();
        router.push("/login");
    };

    return (
        <div className={styles.appContainer}>
            {/* Top Navigation */}
            <nav className={styles.topNav}>
                <div className={styles.navLeft}>
                    <Link href="/dashboard" className={styles.navLogo}>
                        <span className={styles.navLogoIcon}>🩺</span>
                        <span className={styles.navLogoText}>MedicFriend</span>
                    </Link>
                </div>

                <div className={styles.navCenter}>
                    {navItems.map((item) => (
                        <Link
                            key={item.path}
                            href={item.path}
                            className={`${styles.navLink} ${pathname.startsWith(item.path) ? styles.navLinkActive : ""}`}
                        >
                            <span className={styles.navIcon}>{item.icon}</span>
                            <span className={styles.navLabel}>{item.label}</span>
                        </Link>
                    ))}
                </div>

                <div className={styles.navRight}>
                    {/* Profile Dropdown */}
                    <div className={styles.profileDropdownContainer}>
                        <button
                            className={styles.profileButton}
                            onClick={() => setShowProfileMenu(!showProfileMenu)}
                        >
                            <div className={styles.profileAvatar}>
                                {(activeProfile?.name || "U").charAt(0).toUpperCase()}
                            </div>
                            <span className={styles.profileName}>{activeProfile?.name || "User"}</span>
                            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                                <path d="M6 9l6 6 6-6" />
                            </svg>
                        </button>

                        {showProfileMenu && (
                            <div className={styles.profileMenu} onClick={() => setShowProfileMenu(false)}>
                                <div className={styles.profileMenuHeader}>Family Profiles</div>
                                {profiles.map((profile) => (
                                    <button
                                        key={profile.id}
                                        className={`${styles.profileMenuItem} ${profile.id === activeProfile?.id ? styles.profileMenuItemActive : ""}`}
                                        onClick={() => switchProfile(profile.id)}
                                    >
                                        <div className={styles.menuAvatar}>
                                            {profile.name.charAt(0).toUpperCase()}
                                        </div>
                                        <div>
                                            <div className={styles.menuName}>{profile.name}</div>
                                            {profile.is_primary && <span className={styles.primaryBadge}>Primary</span>}
                                        </div>
                                    </button>
                                ))}
                                {profiles.length < 5 && (
                                    <Link href="/onboarding?add=true" className={styles.addProfileBtn}>
                                        + Add Family Member
                                    </Link>
                                )}
                                <div className={styles.profileMenuDivider} />
                                <Link href="/settings" className={styles.profileMenuItem}>
                                    ⚙️ Settings
                                </Link>
                                <button onClick={handleLogout} className={styles.profileMenuItem} style={{ color: "var(--danger)" }}>
                                    🚪 Sign Out
                                </button>
                            </div>
                        )}
                    </div>
                </div>
            </nav>

            {/* Main Content */}
            <main className={styles.mainContent}>{children}</main>
        </div>
    );
}

export default function AppLayout({ children }) {
    return (
        <ProfileProvider>
            <AppLayoutInner>{children}</AppLayoutInner>
        </ProfileProvider>
    );
}
