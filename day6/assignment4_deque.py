"""Queue and sliding window exercises."""

from collections import deque


class BatchQueue:
    """Manage batch tasks using a FIFO queue."""

    def __init__(self) -> None:
        """Initialize an empty queue."""
        self.queue = deque()

    def enqueue(self, task: str) -> None:
        """Add a task.

        Args:
            task: Batch task name.
        """
        self.queue.append(task)

    def dequeue(self) -> str:
        """Remove the first task.

        Returns:
            Removed task.

        Raises:
            IndexError: If the queue is empty.
        """
        return self.queue.popleft()

    def peek(self) -> str:
        """View the next task.

        Returns:
            First task without removing it.

        Raises:
            IndexError: If the queue is empty.
        """
        return self.queue[0]

    def is_empty(self) -> bool:
        """Check the queue.

        Returns:
            True if empty.
        """
        return not self.queue

    def size(self) -> int:
        """Get queue size.

        Returns:
            Number of tasks.
        """
        return len(self.queue)


def main() -> None:
    """Demonstrate FIFO queue operations."""
    queue = BatchQueue()

    for name in ["Batch A", "Batch B", "Batch C", "Batch D", "Batch E"]:
        queue.enqueue(name)

    print("Size:", queue.size())
    print("Next task:", queue.peek())

    while not queue.is_empty():
        print("Processing:", queue.dequeue())

    print("Queue empty:", queue.is_empty())


if __name__ == "__main__":
    main()


def rolling_average(scores: list[int], window: int) -> list[float]:
    """Calculate rolling averages using deque.

    Args:
        scores: List of scores.
        window: Sliding window size.

    Returns:
        List of rounded rolling averages.

    Raises:
        ValueError: If window size is less than one.
    """
    if window < 1:
        raise ValueError("Window must be positive")

    recent = deque(maxlen=window)
    averages = []

    for score in scores:
        recent.append(score)
        averages.append(round(sum(recent) / len(recent), 1))

    return averages


print(rolling_average([80, 90, 70, 85, 95, 60, 75], 3))

# Reflection:
# Deque provides O(1) insertion and removal at both ends.
# List pop(0) takes O(n) because remaining elements must shift.
# This becomes a performance problem in large task queues.
