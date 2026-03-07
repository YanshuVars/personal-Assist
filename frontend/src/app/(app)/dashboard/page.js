"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useAuth } from "@/context/AuthContext";
import { getProfiles, getHealthLogs } from "@/lib/api";
import { ProfileProvider, useProfile } from "@/context/ProfileContext";
import styles from "./dashboard.module.css";

function DashboardInner() {
    const { activeProfile } = useProfile();
    const [logs, setLogs] = useState([]);
    const [streak, setStreak] = useState(0);
    const [loadingLogs, setLoadingLogs] = useState(true);

    useEffect(() => {
        if (activeProfile?.id) {
            loadData();
        }
    }, [activeProfile]);

    const loadData = async () => {
        try {
            setLoadingLogs(true);
            const data = await getHealthLogs(activeProfile.id, 5);
            setLogs(data.logs || []);
            setStreak(data.streak_count || 0);
        } catch (err) {
            console.error("Failed to load dashboard data:", err);
        } finally {
            setLoadingLogs(false);
        }
    };

    const getGreeting = () => {
        const hour = new Date().getHours();
        if (hour < 12) return "Good morning";
        if (hour < 17) return "Good afternoon";
        return "Good evening";
    };

    const quickActions = [
        { id: "log", icon: "📋", label: "Log Health", desc: "Record today's health", href: "/log", color: "#10B981" },
        { id: "chat", icon: "💬", label: "Chat", desc: "Talk to MedicFriend", href: "/chat", color: "#3B82F6" },
        { id: "upload", icon: "📄", label: "Upload Report", desc: "Analyze lab reports", href: "/chat?upload=true", color: "#8B5CF6" },
        { id: "doctor", icon: "🩺", label: "Find Doctor", desc: "Nearby specialists", href: "/doctor", color: "#F59E0B" },
    ];

    const moodEmojis = { 1: "😞", 2: "😟", 3: "😐", 4: "🙂", 5: "😊", 6: "😊", 7: "😀", 8: "😁", 9: "🤩", 10: "🥳" };

    return (
        <div className={styles.dashboard}>
            {/* Greeting */}
            <div className={styles.greeting}>
                <div>
                    <h1 className={styles.greetingTitle}>
                        {getGreeting()}, {activeProfile?.name || "there"} 👋
                    </h1>
                    <p className={styles.greetingSubtitle}>How are you feeling today?</p>
                </div>
                {streak > 0 && (
                    <div className={styles.streakBadge}>
                        🔥 {streak} day streak
                    </div>
                )}
            </div>

            {/* Quick Actions */}
            <div className={styles.actionsGrid}>
                {quickActions.map((action) => (
                    <Link key={action.id} href={action.href} className={styles.actionCard}>
                        <span className={styles.actionIcon} style={{ background: `${action.color}20`, color: action.color }}>
                            {action.icon}
                        </span>
                        <h3 className={styles.actionLabel}>{action.label}</h3>
                        <p className={styles.actionDesc}>{action.desc}</p>
                    </Link>
                ))}
            </div>

            {/* Recent Activity */}
            <div className={styles.section}>
                <h2 className={styles.sectionTitle}>Recent Activity</h2>
                {loadingLogs ? (
                    <div className={styles.loadingRow}><span className="spinner" /></div>
                ) : logs.length === 0 ? (
                    <div className={styles.emptyState}>
                        <p>No health logs yet. Start by logging your health today!</p>
                        <Link href="/log" className="btn-primary" style={{ marginTop: 12 }}>
                            Log Today&apos;s Health
                        </Link>
                    </div>
                ) : (
                    <div className={styles.logsList}>
                        {logs.map((log) => (
                            <div key={log.id} className={styles.logItem}>
                                <div className={styles.logMood}>
                                    {moodEmojis[log.mood_score] || "📋"}
                                </div>
                                <div className={styles.logDetails}>
                                    <div className={styles.logDate}>{log.log_date}</div>
                                    <div className={styles.logSymptoms}>
                                        {(log.symptoms || []).length > 0
                                            ? log.symptoms.join(", ")
                                            : "No symptoms reported"}
                                    </div>
                                </div>
                                <div className={styles.logMoodScore}>
                                    {log.mood_score}/10
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </div>
    );
}

export default function DashboardPage() {
    return <DashboardInner />;
}
