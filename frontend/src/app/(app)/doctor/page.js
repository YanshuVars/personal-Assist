"use client";

import { useState, useEffect, Suspense } from "react";
import { useSearchParams } from "next/navigation";
import { useProfile } from "@/context/ProfileContext";
import { findNearbyDoctors } from "@/lib/api";
import styles from "./doctor.module.css";
import Link from "next/link";

export default function DoctorFinderPage() {
    return (
        <Suspense fallback={<div style={{ display: "flex", justifyContent: "center", padding: 40 }}><span className="spinner" /></div>}>
            <DoctorFinderInner />
        </Suspense>
    );
}

function DoctorFinderInner() {
    const { activeProfile } = useProfile();
    const searchParams = useSearchParams();
    const [specialty, setSpecialty] = useState(searchParams.get("specialty") || "General Physician");
    const [doctors, setDoctors] = useState([]);
    const [loading, setLoading] = useState(false);
    const [searched, setSearched] = useState(false);
    const [locationError, setLocationError] = useState(false);

    const specialties = [
        "General Physician", "Cardiologist", "Neurologist", "Dermatologist",
        "Orthopedic", "ENT", "Psychiatrist", "Endocrinologist", "Pediatrician",
        "Gynecologist", "Ophthalmologist", "Dentist",
    ];

    const handleSearch = async () => {
        setLoading(true);
        setSearched(true);
        try {
            // Try geolocation
            const position = await new Promise((resolve, reject) => {
                navigator.geolocation.getCurrentPosition(resolve, reject, { timeout: 5000 });
            }).catch(() => null);

            const lat = position?.coords.latitude || 28.5355;
            const lng = position?.coords.longitude || 77.3910;
            if (!position) setLocationError(true);

            const data = await findNearbyDoctors(specialty, lat, lng);
            setDoctors(data.doctors || []);
        } catch (err) {
            console.error("Doctor search failed:", err);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className={styles.doctorPage}>
            <div className={styles.header}>
                <h1>🩺 Find Nearby Doctors</h1>
                <Link href="/doctor/summary" className="btn-ghost" style={{ padding: "8px 16px", minHeight: 36, fontSize: 13 }}>
                    📄 Generate Summary
                </Link>
            </div>

            {/* Search Controls */}
            <div className={styles.searchRow}>
                <select className="input-field" value={specialty} onChange={(e) => setSpecialty(e.target.value)} style={{ flex: 1 }}>
                    {specialties.map((s) => <option key={s} value={s}>{s}</option>)}
                </select>
                <button className="btn-primary" style={{ minWidth: 140 }} onClick={handleSearch} disabled={loading}>
                    {loading ? <span className="spinner" style={{ width: 20, height: 20 }} /> : "Search"}
                </button>
            </div>

            {locationError && (
                <p style={{ color: "var(--warning)", fontSize: 13, marginBottom: 16 }}>
                    📍 Location access denied. Showing results for default location (Noida, India).
                </p>
            )}

            {/* Results */}
            {searched && !loading && doctors.length === 0 && (
                <div className={styles.emptyState}>No doctors found for this specialty in your area. Try a different specialty.</div>
            )}

            <div className={styles.doctorGrid}>
                {doctors.map((doc, i) => (
                    <div key={doc.place_id || i} className={styles.doctorCard}>
                        <h3 className={styles.doctorName}>{doc.name}</h3>
                        <p className={styles.doctorSpecialty}>{doc.specialty}</p>
                        <div className={styles.doctorMeta}>
                            <span>⭐ {doc.rating || "N/A"} ({doc.review_count} reviews)</span>
                            <span>📍 {doc.distance_km} km</span>
                        </div>
                        <p className={styles.doctorAddress}>{doc.address}</p>
                        <a href={doc.maps_url} target="_blank" rel="noopener noreferrer" className="btn-ghost" style={{ width: "100%", padding: "8px", minHeight: 36, fontSize: 13, marginTop: 8 }}>
                            Get Directions →
                        </a>
                    </div>
                ))}
            </div>
        </div>
    );
}
