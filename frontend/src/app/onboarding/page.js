"use client";

import { useState, Suspense } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import { useAuth } from "@/context/AuthContext";
import { createProfile } from "@/lib/api";
import styles from "./onboarding.module.css";

const SYMPTOM_OPTIONS = [
    "Diabetes", "Hypertension", "Asthma", "Heart Disease", "Thyroid",
    "Arthritis", "Migraine", "PCOD/PCOS", "Back Pain", "Anxiety/Depression"
];

const GOAL_OPTIONS = [
    "Lose Weight", "Gain Weight", "Build Muscle", "Better Sleep",
    "Manage Stress", "Regular Exercise", "Healthy Diet", "Quit Smoking"
];

export default function OnboardingPage() {
    return (
        <Suspense fallback={<div style={{ display: "flex", justifyContent: "center", alignItems: "center", minHeight: "100vh" }}><span className="spinner spinner-lg" /></div>}>
            <OnboardingInner />
        </Suspense>
    );
}

function OnboardingInner() {
    const [step, setStep] = useState(1);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");
    const { user } = useAuth();
    const router = useRouter();
    const searchParams = useSearchParams();
    const isAddMember = searchParams.get("add") === "true";

    const [formData, setFormData] = useState({
        name: "",
        age: "",
        gender: "",
        height_cm: "",
        weight_kg: "",
        city: "",
        conditions: [],
        medications: "",
        allergies: "",
        family_history: [],
        health_goals: [],
    });

    const updateField = (field, value) => {
        setFormData((prev) => ({ ...prev, [field]: value }));
    };

    const toggleArrayItem = (field, item) => {
        setFormData((prev) => ({
            ...prev,
            [field]: prev[field].includes(item)
                ? prev[field].filter((i) => i !== item)
                : [...prev[field], item],
        }));
    };

    const handleSubmit = async () => {
        setLoading(true);
        setError("");
        try {
            await createProfile({
                ...formData,
                age: formData.age ? parseInt(formData.age) : null,
                height_cm: formData.height_cm ? parseFloat(formData.height_cm) : null,
                weight_kg: formData.weight_kg ? parseFloat(formData.weight_kg) : null,
                is_primary: !isAddMember,
            });
            router.push("/dashboard");
        } catch (err) {
            setError(err.message || "Failed to save profile. Please try again.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className={styles.onboardingPage}>
            <div className={styles.onboardingCard}>
                {/* Progress */}
                <div className={styles.progress}>
                    {[1, 2, 3].map((s) => (
                        <div key={s} className={`${styles.progressStep} ${s <= step ? styles.progressStepActive : ""}`} />
                    ))}
                </div>
                <p className={styles.stepLabel}>
                    Step {step} of 3 — {step === 1 ? "Basic Info" : step === 2 ? "Health Background" : "Your Goals"}
                </p>

                {error && <div style={{ color: "var(--danger)", marginBottom: 16, fontSize: 14 }}>{error}</div>}

                {/* Step 1: Basic Info */}
                {step === 1 && (
                    <div className={styles.stepContent}>
                        <h2 className={styles.stepTitle}>{isAddMember ? "Add Family Member" : "Tell us about yourself"}</h2>
                        <div className={styles.formGrid}>
                            <div className={styles.inputGroup}>
                                <label className="input-label">Full Name *</label>
                                <input className="input-field" placeholder="E.g. Arjun Mehta" value={formData.name} onChange={(e) => updateField("name", e.target.value)} />
                            </div>
                            <div className={styles.inputGroup}>
                                <label className="input-label">Age</label>
                                <input className="input-field" type="number" placeholder="28" value={formData.age} onChange={(e) => updateField("age", e.target.value)} />
                            </div>
                            <div className={styles.inputGroup}>
                                <label className="input-label">Gender</label>
                                <select className="input-field" value={formData.gender} onChange={(e) => updateField("gender", e.target.value)}>
                                    <option value="">Select</option>
                                    <option value="Male">Male</option>
                                    <option value="Female">Female</option>
                                    <option value="Non-binary">Non-binary</option>
                                    <option value="Prefer not to say">Prefer not to say</option>
                                </select>
                            </div>
                            <div className={styles.inputGroup}>
                                <label className="input-label">Height (cm)</label>
                                <input className="input-field" type="number" placeholder="170" value={formData.height_cm} onChange={(e) => updateField("height_cm", e.target.value)} />
                            </div>
                            <div className={styles.inputGroup}>
                                <label className="input-label">Weight (kg)</label>
                                <input className="input-field" type="number" placeholder="70" value={formData.weight_kg} onChange={(e) => updateField("weight_kg", e.target.value)} />
                            </div>
                            <div className={styles.inputGroup}>
                                <label className="input-label">City</label>
                                <input className="input-field" placeholder="New Delhi" value={formData.city} onChange={(e) => updateField("city", e.target.value)} />
                            </div>
                        </div>
                        <button className="btn-primary" style={{ width: "100%", marginTop: 24 }} disabled={!formData.name} onClick={() => setStep(2)}>
                            Next →
                        </button>
                    </div>
                )}

                {/* Step 2: Health Background */}
                {step === 2 && (
                    <div className={styles.stepContent}>
                        <h2 className={styles.stepTitle}>Health Background</h2>
                        <p className={styles.stepSubtitle}>This helps MedicFriend give you personalized guidance. You can skip this and add later.</p>

                        <label className="input-label" style={{ marginTop: 16 }}>Existing Conditions</label>
                        <div className={styles.chipGrid}>
                            {SYMPTOM_OPTIONS.map((item) => (
                                <button key={item} className={`${styles.chip} ${formData.conditions.includes(item) ? styles.chipActive : ""}`} onClick={() => toggleArrayItem("conditions", item)}>
                                    {item}
                                </button>
                            ))}
                        </div>

                        <div className={styles.inputGroup} style={{ marginTop: 20 }}>
                            <label className="input-label">Current Medications</label>
                            <input className="input-field" placeholder="E.g. Metformin 500mg" value={formData.medications} onChange={(e) => updateField("medications", e.target.value)} />
                        </div>

                        <div className={styles.inputGroup}>
                            <label className="input-label">Known Allergies</label>
                            <input className="input-field" placeholder="E.g. Penicillin, Peanuts" value={formData.allergies} onChange={(e) => updateField("allergies", e.target.value)} />
                        </div>

                        <div className={styles.buttonRow}>
                            <button className="btn-ghost" onClick={() => setStep(1)}>← Back</button>
                            <button className="btn-primary" onClick={() => setStep(3)}>Next →</button>
                        </div>
                    </div>
                )}

                {/* Step 3: Goals */}
                {step === 3 && (
                    <div className={styles.stepContent}>
                        <h2 className={styles.stepTitle}>Health Goals</h2>
                        <p className={styles.stepSubtitle}>What are you working towards? We&apos;ll help track your progress.</p>

                        <div className={styles.chipGrid}>
                            {GOAL_OPTIONS.map((item) => (
                                <button key={item} className={`${styles.chip} ${formData.health_goals.includes(item) ? styles.chipActive : ""}`} onClick={() => toggleArrayItem("health_goals", item)}>
                                    {item}
                                </button>
                            ))}
                        </div>

                        <div className={styles.buttonRow} style={{ marginTop: 32 }}>
                            <button className="btn-ghost" onClick={() => setStep(2)}>← Back</button>
                            <button className="btn-primary" onClick={handleSubmit} disabled={loading}>
                                {loading ? <span className="spinner" style={{ width: 20, height: 20 }} /> : "Complete Setup ✓"}
                            </button>
                        </div>
                    </div>
                )}

                {step > 1 && (
                    <p className={styles.skipLink} onClick={() => handleSubmit()}>
                        Skip for now →
                    </p>
                )}
            </div>
        </div>
    );
}
