"""This module defines any initial processes to run when the robot starts."""

from OpenOrchestrator.orchestrator_connection.connection import OrchestratorConnection


def initialize(orchestrator_connection: OrchestratorConnection) -> None:
    """Do all custom startup initializations of the robot."""
    # Udkommenteret 2026-11-26: robotten kører ofte, og OO's log skal kun have fejl
    # og nye mails. Slå linjen til igen, når der skal fejlsøges.
    # orchestrator_connection.log_trace("Initializing.")
