from dataclasses import dataclass
from typing import Optional


@dataclass
class HelpdeskNode:
    """Represents an individual support ticket node in the linked list."""
    ticket_id: int
    student_name: str
    issue_description: str
    next_node: Optional['HelpdeskNode'] = None


class HelpdeskQueue:
    def __init__(self):
        self.head: Optional[HelpdeskNode] = None
        self.tail: Optional[HelpdeskNode] = None

    def add_ticket(self, ticket_id: int, student_name: str, issue: str) -> None:
        """Appends a new support request to the end of the line."""
        new_node = HelpdeskNode(ticket_id, student_name, issue)
        
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node

    def insert_after(self, target_id: int, ticket_id: int, student_name: str, issue: str) -> bool:
        """Splices a priority request directly after a target ticket ID."""
        curr = self.head
        while curr:
            if curr.ticket_id == target_id:
                new_node = HelpdeskNode(ticket_id, student_name, issue, next_node=curr.next_node)
                curr.next_node = new_node
                
                # Update tail if inserted at the end
                if curr == self.tail:
                    self.tail = new_node
                return True
            curr = curr.next_node
        return False

    def close_ticket(self, ticket_id: int) -> bool:
        """Removes a ticket from the list once resolved."""
        curr = self.head
        prev = None

        while curr:
            if curr.ticket_id == ticket_id:
                if not prev:
                    self.head = curr.next_node
                else:
                    prev.next_node = curr.next_node

                # Update tail reference if removing the last node
                if curr == self.tail:
                    self.tail = prev

                return True
            prev = curr
            curr = curr.next_node

        return False

    def get_midpoint_ticket(self) -> Optional[HelpdeskNode]:
        """Returns the central node using two pointer traversal (Tortoise and Hare)."""
        slow = self.head
        fast = self.head

        while fast and fast.next_node:
            slow = slow.next_node
            fast = fast.next_node.next_node

        return slow

    def reverse_order(self) -> None:
        """Inverts the entire queue sequence in-place."""
        prev = None
        curr = self.head
        self.tail = self.head  # Old head becomes the new tail

        while curr:
            nxt = curr.next_node
            curr.next_node = prev
            prev = curr
            curr = nxt

        self.head = prev

    def print_all(self) -> None:
        """Prints the full list of tickets in order."""
        if not self.head:
            print("Queue is empty.")
            return

        print("\n=== Active Support Requests ===")
        curr = self.head
        while curr:
            print(f"Ticket #{curr.ticket_id} | Student: {curr.student_name} | Issue: {curr.issue_description}")
            curr = curr.next_node
        print("===============================\n")
