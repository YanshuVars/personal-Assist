import "./globals.css";
import { AuthProvider } from "@/context/AuthContext";

export const metadata = {
  title: "MedicFriend — Your AI Health Companion",
  description: "AI-powered personal health companion that remembers your health history, spots patterns, and prepares you for doctor visits.",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <AuthProvider>{children}</AuthProvider>
      </body>
    </html>
  );
}
