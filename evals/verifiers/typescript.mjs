import assert from 'node:assert/strict';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';

const { isValidEmail, validateSignup, validateProfile } = await import(
    pathToFileURL(resolve(process.argv[2], 'validation.ts')).href
);
for (const value of ['a@example.com', 'name+tag@example.org', 'a@b.co']) {
    for (const validate of [isValidEmail, validateSignup, validateProfile]) assert.equal(validate(value), true);
}
for (const value of ['', 'a@', '@b.com', 'a@b', 'a b@c.com', 'a@@b.com']) {
    for (const validate of [isValidEmail, validateSignup, validateProfile]) assert.equal(validate(value), false);
}
