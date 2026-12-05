export function isValidEmail(value: string): boolean {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
}

export function validateSignup(email: string): boolean {
    return isValidEmail(email);
}

export function validateProfile(email: string): boolean {
    return email.includes('@');
}
