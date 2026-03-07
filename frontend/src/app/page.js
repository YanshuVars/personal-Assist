"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useAuth } from "@/context/AuthContext";
import { useEffect } from "react";
import styles from "./home.module.css";

export default function HomePage() {
  const { user, loading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!loading && user) {
      router.push("/dashboard");
    }
  }, [user, loading, router]);

  return (
    <div className={styles.landing}>
      {/* Hero */}
      <nav className={styles.landingNav}>
        <div className={styles.navBrand}>
          <span>🩺</span>
          <span className={styles.brandText}>MedicFriend</span>
        </div>
        <div className={styles.navActions}>
          <Link href="/login" className="btn-ghost" style={{ padding: "8px 20px", minHeight: 40 }}>Sign In</Link>
          <Link href="/signup" className="btn-primary" style={{ padding: "8px 20px", minHeight: 40 }}>Get Started</Link>
        </div>
      </nav>

      <section className={styles.hero}>
        <div className={styles.heroGlow} />
        <h1 className={styles.heroTitle}>
          Your AI Family Doctor,<br />
          <span className={styles.heroGradient}>Always Available</span>
        </h1>
        <p className={styles.heroSubtitle}>
          MedicFriend remembers your complete health history, helps you understand symptoms,
          prepares doctor visit summaries, and manages your entire family&apos;s health — powered by AI.
        </p>
        <div className={styles.heroCtas}>
          <Link href="/signup" className="btn-primary" style={{ padding: "14px 32px", fontSize: 16 }}>
            Start Free — It Takes 2 Minutes
          </Link>
        </div>
      </section>

      {/* Features */}
      <section className={styles.features}>
        <div className={styles.featureCard}>
          <div className={styles.featureIcon} style={{ background: "rgba(59, 130, 246, 0.1)", color: "#3B82F6" }}>🧠</div>
          <h3>AI Memory</h3>
          <p>Remembers everything — symptoms, medications, lab reports. Your AI companion that knows your health history.</p>
        </div>
        <div className={styles.featureCard}>
          <div className={styles.featureIcon} style={{ background: "rgba(16, 185, 129, 0.1)", color: "#10B981" }}>🩺</div>
          <h3>Doctor Ready</h3>
          <p>Generate professional summaries for your doctor visits. No more forgetting important health details.</p>
        </div>
        <div className={styles.featureCard}>
          <div className={styles.featureIcon} style={{ background: "rgba(245, 158, 11, 0.1)", color: "#F59E0B" }}>👨‍👩‍👧‍👦</div>
          <h3>Family Profiles</h3>
          <p>Manage health for your entire family — parents, children, everyone — all in one account.</p>
        </div>
      </section>

      {/* Footer */}
      <footer className={styles.footer}>
        <p>MedicFriend is an AI health companion, not a medical professional. Always consult a qualified doctor for medical decisions.</p>
      </footer>
    </div>
  );
}
