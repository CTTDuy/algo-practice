// LeetCode provides PriorityQueue to every TypeScript solution, so the files do not declare it.
declare class PriorityQueue<T> {
    constructor(compare: (a: T, b: T) => number);
    enqueue(value: T): PriorityQueue<T>;
    dequeue(): T | null;
    front(): T | null;
    isEmpty(): boolean;
    size(): number;
}
