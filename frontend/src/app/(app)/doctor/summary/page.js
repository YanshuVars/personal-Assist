"use client";

import { useState } from "react";
import { useProfile } from "@/context/ProfileContext";
import { generateSummary, getSummaryHistory } from "@/lib/api";
import styles from "./summary.module.css";

export default function DoctorSummaryPage() {
    const { activeProfile } = useProfile();
    const [complaint, setComplaint] = useState("");
    const [generating, setGenerating] = useState(false);
    const [result, setResult] = useState(null);
    const [step, setStep] = useState(0); // 0=input, 1=retrieving, 2=analyzing, 3=done

    const handleGenerate = async () => {
        if (!activeProfile?.id) return;
        setGenerating(true);

        // Animate steps
        setStep(1);
        await new Promise(r => setTimeout(r, 1200));
        setStep(2);

        try {
            const data = await generateSummary(activeProfile.id, complaint);
            setStep(3);
            setResult(data);
        } catch (err) {
            setStep(0);
            alert("Failed to generate summary. Please try again.");
        } finally {
            setGenerating(false);
        }
    };

    return (
        <div className={styles.summaryPage}>
            <div className={styles.summaryCard}>
                <h1 className={styles.title}>📄 Doctor Summary</h1>
                <p className={styles.subtitle}>Generate a comprehensive summary of your health data for your next doctor visit.</p>

                {!result ? (
                    <>
                        {/* Progress Steps */}
                        {generating && (
                            <div className={styles.progressSteps}>
                                <div className={`${styles.pStep} ${step >= 1 ? styles.pStepActive : ""}`}>
                                    <span className={styles.pDot} /><span>Retrieving health history...</span>
                                </div>
                                <div className={`${styles.pStep} ${step >= 2 ? styles.pStepActive : ""}`}>
                                    <span className={styles.pDot} /><span>Analyzing with AI...</span>
                                </div>
                                <div className={`${styles.pStep} ${step >= 3 ? styles.pStepActive : ""}`}>
                                    <span className={styles.pDot} /><span>Formatting summary...</span>
                                </div>
                            </div>
                        )}

                        {!generating && (
                            <>
                                <div style={{ marginBottom: 20 }}>
                                    <label className="input-label">What&apos;s your main concern? (optional)</label>
                                    <textarea
                                        className="input-field"
                                        placeholder="E.g. recurring headaches for the past week..."
                                        rows={3}
                                        value={complaint}
                                        onChange={(e) => setComplaint(e.target.value)}
                                    />
                                </div>
                                <button className="btn-primary" style={{ width: "100%" }} onClick={handleGenerate}>
                                    Generate Summary
                                </button>
                            </>
                        )}
                    </>
                ) : (
                    <div className={styles.resultSection}>
                        <div className={styles.summaryContent}>
                            <pre className={styles.summaryText}>{result.summary_text}</pre>
                        </div>
                        <div className={styles.resultActions}>
                            <div className={styles.specialistBadge}>
                                Recommended: <strong>{result.recommended_specialist}</strong>
                            </div>
                            <a
                                href={`/doctor?specialty=${result.recommended_specialist}`}
                                className="btn-primary"
                            >
                                🩺 Find a {result.recommended_specialist}
                            </a>
                            <button className="btn-ghost" onClick={() => { setResult(null); setStep(0); }}>
                                Generate Another
                            </button>
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
}
