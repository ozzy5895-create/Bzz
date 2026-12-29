
import { auth } from "./firebase.js";

import {
  createUserWithEmailAndPassword,
  signInWithEmailAndPassword,
  sendEmailVerification,
  signOut,
  onAuthStateChanged
} from "https://www.gstatic.com/firebasejs/13.5.1/firebase-auth.js";

// Register
export async function register(email, password) {

  const credential = await createUserWithEmailAndPassword(
    auth,
    email,
    password
  );

  try {

    await sendEmailVerification(credential.user);

  } catch (error) {

    await signOut(auth);
    throw error;

  }

  await signOut(auth);

  return credential;
}

// Login
export async function login(email, password) {

  const credential = await signInWithEmailAndPassword(
    auth,
    email,
    password
  );

  await credential.user.reload();

  if (!credential.user.emailVerified) {

    await signOut(auth);

    throw new Error(
      "Please verify your email before logging in. Check your inbox."
    );

  }

  return credential;
}

// Logout
export async function logout() {
  return await signOut(auth);
}

// Track login state
export function observeAuth(callback) {

  return onAuthStateChanged(auth, async (user) => {

    if (user) {

      await user.reload();

      if (!user.emailVerified) {

        await signOut(auth);
        callback(null);
        return;

      }

    }

    callback(user);

  });

}
