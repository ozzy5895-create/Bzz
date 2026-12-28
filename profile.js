
import { auth, db } from "./firebase.js";

import {
  doc,
  setDoc,
  getDoc,
  serverTimestamp
} from "https://www.gstatic.com/firebasejs/13.5.1/firebase-firestore.js";

export async function createProfile(username) {
  const user = auth.currentUser;

  if (!user) {
    throw new Error("You must be logged in.");
  }

  const profileRef = doc(db, "players", user.uid);

  const existingProfile = await getDoc(profileRef);

  if (existingProfile.exists()) {
    throw new Error("Profile already exists.");
  }

  await setDoc(profileRef, {
    uid: user.uid,
    username: username,
    email: user.email,
    createdAt: serverTimestamp(),
    gamesPlayed: 0
  });
}

export async function getProfile() {
  const user = auth.currentUser;

  if (!user) {
    throw new Error("You must be logged in.");
  }

  const profileRef = doc(db, "players", user.uid);
  const snapshot = await getDoc(profileRef);

  if (!snapshot.exists()) {
    return null;
  }

  return snapshot.data();
}
