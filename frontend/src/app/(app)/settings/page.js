"use client";

import { useAuth } from "@/context/AuthContext";
import { useProfile } from "@/context/ProfileContext";
import { useRouter } from "next/navigation";
import styles from "./settings.module.css";

export default function SettingsPage() {
    const { user, logout } = useAuth();
    const { activeProfile } = useProfile();
    const router = useRouter();

    const handleLogout = async () => {
        await logout();
        router.push("/login");
    };

    return (
        <div className={styles.settingsPage}>
            <h1 className={styles.title}>⚙️ Settings</h1>

            <div className={styles.section}>
                <h2 className={styles.sectionTitle}>Account</h2>
                <div className={styles.card}>
                    <div className={styles.row}>
                        <span className={styles.label}>Email</span>
                        <span className={styles.value}>{user?.email || "—"}</span>
                    </div>
                    <div className={styles.row}>
                        <span className={styles.label}>Active Profile</span>
                        <span className={styles.value}>{activeProfile?.name || "—"}</span>
                    </div>
                    <div className={styles.row}>
                        <span className={styles.label}>City</span>
                        <span className={styles.value}>{activeProfile?.city || "—"}</span>
                    </div>
                </div>
            </div>

            <div className={styles.section}>
                <h2 className={styles.sectionTitle}>Health Profile</h2>
                <div className={styles.card}>
                    <div className={styles.row}>
                        <span className={styles.label}>Conditions</span>
                        <span className={styles.value}>{(activeProfile?.conditions || []).join(", ") || "None"}</span>
                    </div>
                    <div className={styles.row}>
                        <span className={styles.label}>Medications</span>
                        <span className={styles.value}>{activeProfile?.medications || "None"}</span>
                    </div>
                    <div className={styles.row}>
                        <span className={styles.label}>Allergies</span>
                        <span className={styles.value}>{activeProfile?.allergies || "None"}</span>
                    </div>
                </div>
            </div>

            <div className={styles.section}>
                <button className="btn-danger" onClick={handleLogout} style={{ width: "100%" }}>
                    🚪 Sign Out
                </button>
            </div>

            <p className={styles.disclaimer}>
                MedicFriend is an AI health companion, not a medical professional. Always consult a doctor for medical decisions.
            </p>
        </div>
    );
}
