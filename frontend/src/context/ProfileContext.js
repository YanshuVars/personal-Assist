"use client";

import { createContext, useContext, useEffect, useState } from "react";
import { useAuth } from "./AuthContext";
import { getProfiles } from "@/lib/api";

const ProfileContext = createContext({});

export function ProfileProvider({ children }) {
    const { user } = useAuth();
    const [profiles, setProfiles] = useState([]);
    const [activeProfile, setActiveProfile] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        if (user) {
            loadProfiles();
        } else {
            setProfiles([]);
            setActiveProfile(null);
            setLoading(false);
            setError(null);
        }
    }, [user]);

    const loadProfiles = async () => {
        try {
            setLoading(true);
            setError(null);
            const data = await getProfiles();
            const profileList = data.profiles || [];
            setProfiles(profileList);

            // Set active profile — primary first, or first available
            const primary = profileList.find((p) => p.is_primary);
            setActiveProfile(primary || profileList[0] || null);
        } catch (err) {
            console.error("Failed to load profiles:", err);
            setError(err.message || "Failed to load profiles");
            // DON'T reset profiles on error — keep stale data if we had any
        } finally {
            setLoading(false);
        }
    };

    const switchProfile = (profileId) => {
        const profile = profiles.find((p) => p.id === profileId);
        if (profile) {
            setActiveProfile(profile);
        }
    };

    return (
        <ProfileContext.Provider
            value={{
                profiles,
                activeProfile,
                loading,
                error,
                switchProfile,
                loadProfiles,
            }}
        >
            {children}
        </ProfileContext.Provider>
    );
}

export const useProfile = () => useContext(ProfileContext);
