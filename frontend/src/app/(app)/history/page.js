"use client";

import { useEffect, useState } from "react";
import { useProfile } from "@/context/ProfileContext";
import { getHealthLogs } from "@/lib/api";
import styles from "./history.module.css";

export default function HistoryPage() {
    const { activeProfile } = useProfile();
    const [logs, setLogs] = useState([]);
    const [loading, setLoading] = useState(true);
    const [expandedId, setExpandedId] = useState(null);

    useEffect(() => {
        if (activeProfile?.id) loadLogs();
    }, [activeProfile]);

    const loadLogs = async () => {
        try {
            setLoading(true);
            const data = await getHealthLogs(activeProfile.id, 60);
            setLogs(data.logs || []);
        } catch (err) {
            console.error("Failed to load history:", err);
        } finally {
            setLoading(false);
        }
    };

    const moodEmojis = { 1: "😞", 2: "😟", 3: "😐", 4: "😐", 5: "🙂", 6: "🙂", 7: "😊", 8: "😀", 9: "😁", 10: "🤩" };

    return (
        <div className={styles.historyPage}>
            <h1 className={styles.title}>📊 Health History</h1>
            <p className={styles.subtitle}>Your complete health log history for {activeProfile?.name || "this profile"}</p>

            {loading ? (
                <div className={styles.loadingCenter}><span className="spinner" /></div>
            ) : logs.length === 0 ? (
                <div className={styles.emptyState}>No health logs yet. Start logging daily to build your health history.</div>
            ) : (
                <div className={styles.logsList}>
                    {logs.map((log) => (
                        <div key={log.id} className={styles.logRow} onClick={() => setExpandedId(expandedId === log.id ? null : log.id)}>
                            <div className={styles.logHeader}>
                                <span className={styles.logMood}>{moodEmojis[log.mood_score] || "📋"}</span>
                                <div className={styles.logInfo}>
                                    <span className={styles.logDate}>{log.log_date}</span>
                                    <span className={styles.logSymptomCount}>{(log.symptoms || []).length} symptoms</span>
                                </div>
                                <span className={styles.logScore}>{log.mood_score}/10</span>
                                <span className={styles.expandIcon}>{expandedId === log.id ? "▲" : "▼"}</span>
                            </div>
                            {expandedId === log.id && (
                                <div className={styles.logExpanded}>
                                    {log.symptoms?.length > 0 && <p><strong>Symptoms:</strong> {log.symptoms.join(", ")}</p>}
                                    {log.symptom_notes && <p><strong>Notes:</strong> {log.symptom_notes}</p>}
                                    {log.sleep_hours != null && <p><strong>Sleep:</strong> {log.sleep_hours}h</p>}
                                    {log.water_glasses != null && <p><strong>Water:</strong> {log.water_glasses} glasses</p>}
                                    {log.exercise_level && <p><strong>Exercise:</strong> {log.exercise_level}</p>}
                                    {log.bp_systolic && <p><strong>BP:</strong> {log.bp_systolic}/{log.bp_diastolic}</p>}
                                    {log.blood_sugar && <p><strong>Blood Sugar:</strong> {log.blood_sugar} mg/dL</p>}
                                </div>
                            )}
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
