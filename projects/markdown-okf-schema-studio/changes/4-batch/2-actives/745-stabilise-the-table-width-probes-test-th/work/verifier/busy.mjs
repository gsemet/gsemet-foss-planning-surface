// One CPU busy loop, no memory load. Prints its PID; ends by itself after 15 minutes.
console.log(`busy pid ${process.pid}`);
const until = Date.now() + 15 * 60_000;
while (Date.now() < until) { /* spin */ }
