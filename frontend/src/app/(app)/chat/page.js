"use client";

import { useState, useEffect, useRef } from "react";
import { useProfile } from "@/context/ProfileContext";
import { sendChatMessage, getChatHistory } from "@/lib/api";
import styles from "./chat.module.css";

export default function ChatPage() {
    const { activeProfile } = useProfile();
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState("");
    const [loading, setLoading] = useState(false);
    const [loadingHistory, setLoadingHistory] = useState(true);
    const [emergency, setEmergency] = useState(null);
    const chatEndRef = useRef(null);

    useEffect(() => {
        if (activeProfile?.id) loadHistory();
    }, [activeProfile]);

    useEffect(() => {
        chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
    }, [messages]);

    const loadHistory = async () => {
        try {
            setLoadingHistory(true);
            const data = await getChatHistory(activeProfile.id);
            setMessages(data.messages || []);
        } catch (err) {
            console.error("Failed to load chat history:", err);
        } finally {
            setLoadingHistory(false);
        }
    };

    const handleSend = async () => {
        if (!input.trim() || loading || !activeProfile?.id) return;
        const userMessage = input.trim();
        setInput("");

        // Optimistic add user message
        const tempUserMsg = {
            id: "temp_user_" + Date.now(),
            role: "user",
            message_text: userMessage,
            created_at: new Date().toISOString(),
        };
        setMessages((prev) => [...prev, tempUserMsg]);
        setLoading(true);

        try {
            const result = await sendChatMessage(activeProfile.id, userMessage);

            if (result.response_type === "emergency") {
                setEmergency(result.emergency_data);
                setLoading(false);
                return;
            }

            const aiMsg = {
                id: "ai_" + Date.now(),
                role: "assistant",
                message_text: result.conversational_text,
                action_card: result.action_card,
                created_at: new Date().toISOString(),
            };
            setMessages((prev) => [...prev, aiMsg]);
        } catch (err) {
            const errorMsg = {
                id: "error_" + Date.now(),
                role: "assistant",
                message_text: "Sorry, something went wrong. Please try again.",
                created_at: new Date().toISOString(),
            };
            setMessages((prev) => [...prev, errorMsg]);
        } finally {
            setLoading(false);
        }
    };

    const handleKeyDown = (e) => {
        if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            handleSend();
        }
    };

    const dismissEmergency = () => setEmergency(null);

    return (
        <div className={styles.chatContainer}>
            {/* Emergency Overlay */}
            {emergency && (
                <div className={styles.emergencyOverlay}>
                    <div className={styles.emergencyCard}>
                        <h2 className={styles.emergencyTitle}>🚨 {emergency.headline}</h2>
                        <p className={styles.emergencyText}>{emergency.explanation}</p>
                        <a href={`tel:${emergency.call_number}`} className={styles.emergencyCallBtn}>
                            📞 Call {emergency.call_number} Now
                        </a>
                        <button className={styles.emergencyHospitalBtn} onClick={() => window.open("https://www.google.com/maps/search/hospital+near+me")}>
                            🏥 Find Nearest Hospital
                        </button>
                        <p className={styles.emergencyNote}>If someone is with you, show them this screen.</p>
                        <button className={styles.emergencyDismiss} onClick={dismissEmergency}>
                            I&apos;m okay, continue normally
                        </button>
                    </div>
                </div>
            )}

            {/* Chat Messages */}
            <div className={styles.messagesArea}>
                {loadingHistory ? (
                    <div className={styles.loadingCenter}><span className="spinner" /></div>
                ) : messages.length === 0 ? (
                    <div className={styles.welcomeMessage}>
                        <div className={styles.welcomeIcon}>🩺</div>
                        <h3>Welcome to MedicFriend</h3>
                        <p>I&apos;m your AI health companion. Ask me anything about your health — symptoms, medications, lifestyle, or preparing for doctor visits.</p>
                        <div className={styles.suggestionChips}>
                            {["I've been having headaches lately", "Help me understand my lab report", "I feel tired all the time"].map((s) => (
                                <button key={s} className={styles.suggestionChip} onClick={() => { setInput(s); }}>
                                    {s}
                                </button>
                            ))}
                        </div>
                    </div>
                ) : (
                    messages.map((msg) => (
                        <div key={msg.id} className={`${styles.messageBubble} ${msg.role === "user" ? styles.userMesssage : styles.aiMessage}`}>
                            <div className={styles.messageText}>{msg.message_text}</div>
                            {msg.action_card && <ActionCard data={msg.action_card} />}
                            <span className={styles.messageTime}>
                                {new Date(msg.created_at).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
                            </span>
                        </div>
                    ))
                )}
                {loading && (
                    <div className={`${styles.messageBubble} ${styles.aiMessage}`}>
                        <div className={styles.typingDots}>
                            <span /><span /><span />
                        </div>
                    </div>
                )}
                <div ref={chatEndRef} />
            </div>

            {/* Input Bar */}
            <div className={styles.inputBar}>
                <textarea
                    className={styles.chatInput}
                    placeholder="Describe your symptoms or ask a health question..."
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyDown={handleKeyDown}
                    rows={1}
                    disabled={loading}
                />
                <button className={styles.sendBtn} onClick={handleSend} disabled={!input.trim() || loading}>
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z" />
                    </svg>
                </button>
            </div>
        </div>
    );
}

function ActionCard({ data }) {
    if (!data) return null;
    return (
        <div className={styles.actionCard}>
            {data.home_care?.length > 0 && (
                <div className={styles.actionSection}>
                    <h4 className={styles.actionSectionTitle} style={{ color: "var(--success)" }}>🏠 Home Care</h4>
                    <ul>{data.home_care.map((item, i) => <li key={i}>{item}</li>)}</ul>
                </div>
            )}
            {data.watch_for?.length > 0 && (
                <div className={styles.actionSection}>
                    <h4 className={styles.actionSectionTitle} style={{ color: "var(--warning)" }}>👁 Watch For</h4>
                    <ul>{data.watch_for.map((item, i) => <li key={i}>{item}</li>)}</ul>
                </div>
            )}
            {data.see_doctor_if?.length > 0 && (
                <div className={styles.actionSection}>
                    <h4 className={styles.actionSectionTitle} style={{ color: "var(--danger)" }}>🩺 See a Doctor If</h4>
                    <ul>{data.see_doctor_if.map((item, i) => <li key={i}>{item}</li>)}</ul>
                </div>
            )}
            {(data.show_find_doctor || data.show_generate_summary) && (
                <div className={styles.actionButtons}>
                    {data.show_find_doctor && (
                        <a href={`/doctor?specialty=${data.recommended_specialty || ""}`} className={styles.actionBtn}>
                            🩺 Find a {data.recommended_specialty || "Doctor"}
                        </a>
                    )}
                    {data.show_generate_summary && (
                        <a href="/doctor/summary" className={styles.actionBtnGhost}>
                            📄 Generate Summary
                        </a>
                    )}
                </div>
            )}
        </div>
    );
}
