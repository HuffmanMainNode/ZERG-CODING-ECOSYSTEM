# Zerg Studio Architecture

## Purpose
Provide a local-first human operator surface for the Zerg Coding control plane.

## Client responsibilities
Project selection; runtime connection management; intent capture; task decomposition review; contract and permission inspection; swarm status; budget and admission visibility; patch review; evidence inspection; human approval; feedback; checkpoint and recovery workflows.

## Authority boundary
Studio presents and transmits human decisions. Hive Core owns orchestration state. Task Contracts own work boundaries. Safe Workspaces owns workspace isolation. Resource Governor owns admission decisions. Observatory owns event/evidence records. Continuity Center owns lifecycle lineage and recovery records.

Studio must not silently override these authorities or treat a worker's success message as verified completion.

## Local-first architecture
Desktop client -> local service/API -> local persistence and event bus -> configured runtime adapters. Remote inference providers are optional and user-selected. Core project state remains inspectable and exportable locally.

## Hardware constraints
No local LLM is required. Keep baseline memory and CPU use low, load large views on demand, bound event buffers, and avoid heavyweight background services. The app should degrade gracefully on low-memory systems.

## Security
Platform secure credential storage; explicit network permissions; visible tool activity; approval gates; safe cancellation; patch inspection; privacy controls; local data export; and no hidden work after termination.

## Packaging
Windows installer/portable, macOS DMG, and Linux AppImage are target formats, not released artifacts.

## Status
Product architecture proposal. No installable application or tested desktop runtime is claimed.