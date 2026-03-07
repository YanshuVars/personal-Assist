"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { useProfile } from "@/context/ProfileContext";
import { submitHealthLog } from "@/lib/api";
import styles from "./log.module.css";

const SYMPTOMS = [
    "Headache", "Fatigue", "Fever", "Body Pain", "Nausea",
    "Cough", "Cold", "Sore Throat", "Dizziness", "Back Pain",
    "Stomach Pain", "Anxiety", "Insomnia", "Acidity", "Shortness of Breath",
];

export default function LogPage() {
    const { activeProfile } = useProfile();
    const router = useRouter();
    const [loading, setLoading] = useState(false);
    const [success, setSuccess] = useState(null);
    const [chatSuggestion, setChatSuggestion] = useState(null);

    const [form, setForm] = useState({
        mood_score: 7,
        symptoms: [],
        symptom_notes: "",
        bp_systolic: "",
        bp_diastolic: "",
        blood_sugar: "",
        temperature: "",
        sleep_hours: 7,
        water_glasses: 6,
        exercise_level: "",
        medications_taken: {},
    });

    const toggleSymptom = (symptom) => {
        setForm((prev) => ({
            ...prev,
            symptoms: prev.symptoms.includes(symptom)
                ? prev.symptoms.filter((s) => s !== symptom)
                : [...prev.symptoms, symptom],
        }));
    };

    const moodEmojis = ["😞", "😟", "😐", "😐", "🙂", "🙂", "😊", "😀", "😁", "🤩"];

    const handleSubmit = async (e) => {
        e.preventDefault();
        if (!activeProfile?.id) return;
        setLoading(true);

        try {
            const data = await submitHealthLog({
                profile_id: activeProfile.id,
                mood_score: form.mood_score,
                symptoms: form.symptoms,
                symptom_notes: form.symptom_notes,
                bp_systolic: form.bp_systolic ? parseInt(form.bp_systolic) : null,
                bp_diastolic: form.bp_diastolic ? parseInt(form.bp_diastolic) : null,
                blood_sugar: form.blood_sugar ? parseFloat(form.blood_sugar) : null,
                temperature: form.temperature ? parseFloat(form.temperature) : null,
                sleep_hours: form.sleep_hours,
                water_glasses: form.water_glasses,
                exercise_level: form.exercise_level || null,
                medications_taken: form.medications_taken,
            });

            if (data.success) {
                setSuccess(data);
                if (data.show_chat_suggestion) {
                    setChatSuggestion(data.chat_suggestion_message);
                }
            } else if (data.error === "log_already_exists") {
                setSuccess({ already_exists: true, existing_log_id: data.existing_log_id });
            }
        } catch (err) {
            alert("Failed to save. Please try again.");
        } finally {
            setLoading(false);
        }
    };

    if (success) {
        return (
            <div className={styles.successScreen}>
                <div className={styles.successCard}>
                    <div className={styles.successIcon}>{success.already_exists ? "📋" : "✅"}</div>
                    <h2>{success.already_exists ? "Already Logged Today" : "Health Logged!"}</h2>
                    <p>{success.already_exists
                        ? "You've already submitted a health log today."
                        : `Great job! ${success.streak_count > 1 ? `🔥 ${success.streak_count} day streak!` : ""}`
                    }</p>
                    {chatSuggestion && (
                        <div className={styles.chatSuggestion}>
                            <p>{chatSuggestion}</p>
                            <button className="btn-primary" onClick={() => router.push("/chat")}>
                                💬 Chat About This
                            </button>
                        </div>
                    )}
                    <button className="btn-ghost" style={{ marginTop: 16 }} onClick={() => router.push("/dashboard")}>
                        Back to Dashboard
                    </button>
                </div>
            </div>
        );
    }

    return (
        <div className={styles.logPage}>
            <div className={styles.logCard}>
                <h1 className={styles.logTitle}>How are you feeling today?</h1>
                <p className={styles.logDate}>{new Date().toLocaleDateString("en-IN", { weekday: "long", year: "numeric", month: "long", day: "numeric" })}</p>

                <form onSubmit={handleSubmit}>
                    {/* Mood */}
                    <div className={styles.section}>
                        <label className="input-label">Mood</label>
                        <div className={styles.moodSlider}>
                            <span className={styles.moodEmoji}>{moodEmojis[form.mood_score - 1]}</span>
                            <input type="range" min={1} max={10} value={form.mood_score} onChange={(e) => setForm((p) => ({ ...p, mood_score: parseInt(e.target.value) }))} className={styles.slider} />
                            <span className={styles.moodValue}>{form.mood_score}/10</span>
                        </div>
                    </div>

                    {/* Symptoms */}
                    <div className={styles.section}>
                        <label className="input-label">Symptoms (select all that apply)</label>
                        <div className={styles.chipGrid}>
                            {SYMPTOMS.map((s) => (
                                <button type="button" key={s} className={`${styles.chip} ${form.symptoms.includes(s) ? styles.chipActive : ""}`} onClick={() => toggleSymptom(s)}>
                                    {s}
                                </button>
                            ))}
                        </div>
                        <textarea className="input-field" placeholder="Any other symptoms or notes..." rows={2} style={{ marginTop: 12 }} value={form.symptom_notes} onChange={(e) => setForm((p) => ({ ...p, symptom_notes: e.target.value }))} />
                    </div>

                    {/* Vitals */}
                    <div className={styles.section}>
                        <label className="input-label">Vitals (optional)</label>
                        <div className={styles.vitalsGrid}>
                            <div>
                                <label className="input-label" style={{ fontSize: 12 }}>BP (mmHg)</label>
                                <div style={{ display: "flex", gap: 8 }}>
                                    <input className="input-field" placeholder="120" value={form.bp_systolic} onChange={(e) => setForm((p) => ({ ...p, bp_systolic: e.target.value }))} />
                                    <span style={{ color: "var(--text-disabled)", padding: "12px 0" }}>/</span>
                                    <input className="input-field" placeholder="80" value={form.bp_diastolic} onChange={(e) => setForm((p) => ({ ...p, bp_diastolic: e.target.value }))} />
                                </div>
                            </div>
                            <div>
                                <label className="input-label" style={{ fontSize: 12 }}>Blood Sugar</label>
                                <input className="input-field" placeholder="mg/dL" value={form.blood_sugar} onChange={(e) => setForm((p) => ({ ...p, blood_sugar: e.target.value }))} />
                            </div>
                            <div>
                                <label className="input-label" style={{ fontSize: 12 }}>Temperature</label>
                                <input className="input-field" placeholder="°F" value={form.temperature} onChange={(e) => setForm((p) => ({ ...p, temperature: e.target.value }))} />
                            </div>
                        </div>
                    </div>

                    {/* Lifestyle */}
                    <div className={styles.section}>
                        <label className="input-label">Sleep Hours</label>
                        <div className={styles.moodSlider}>
                            <span>😴</span>
                            <input type="range" min={0} max={12} step={0.5} value={form.sleep_hours} onChange={(e) => setForm((p) => ({ ...p, sleep_hours: parseFloat(e.target.value) }))} className={styles.slider} />
                            <span className={styles.moodValue}>{form.sleep_hours}h</span>
                        </div>
                    </div>

                    <div className={styles.section}>
                        <label className="input-label">Water Intake</label>
                        <div className={styles.moodSlider}>
                            <span>💧</span>
                            <input type="range" min={0} max={15} value={form.water_glasses} onChange={(e) => setForm((p) => ({ ...p, water_glasses: parseInt(e.target.value) }))} className={styles.slider} />
                            <span className={styles.moodValue}>{form.water_glasses} glasses</span>
                        </div>
                    </div>

                    <div className={styles.section}>
                        <label className="input-label">Exercise</label>
                        <div className={styles.exerciseRow}>
                            {["None", "Light", "Moderate", "Heavy"].map((level) => (
                                <button type="button" key={level} className={`${styles.exerciseBtn} ${form.exercise_level === level ? styles.exerciseBtnActive : ""}`} onClick={() => setForm((p) => ({ ...p, exercise_level: level }))}>
                                    {level}
                                </button>
                            ))}
                        </div>
                    </div>

                    <button type="submit" className="btn-primary" style={{ width: "100%", marginTop: 24 }} disabled={loading}>
                        {loading ? <span className="spinner" style={{ width: 20, height: 20 }} /> : "Submit Today's Log ✓"}
                    </button>
                </form>
            </div>
        </div>
    );
}
