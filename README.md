# Trading Risk Manager V5

## Architecture Overview

**Backend**: Daemon (Always-on brain)
- Runs in background, connects to broker API
- Watches positions/PnL, applies risk rules
- Enforces actions (flatten, cancel, block)

**Frontend**: TUI (Terminal UI)
- Lightweight terminal interface
- Shows status (PnL, positions, risk lights, logs)
- Allows mode switching (SAFE/DRY/ARMED)
- Provides hotkeys for control

## Project Structure

```
├── backend/           # Daemon backend
│   ├── core/         # Core daemon logic
│   ├── api/          # Broker API integration
│   ├── risk/         # Risk management rules
│   └── config/       # Configuration management
├── frontend/         # TUI frontend
│   ├── ui/           # Terminal UI components
│   ├── menus/        # Menu system
│   └── config/       # Frontend configuration
└── docs/             # API documentation
```

## Development Rules

- Keep files under 300 lines (target 100-200)
- Single responsibility per file
- Modular and well-documented
- Test thoroughly before moving to next module
- Never break working functionality during improvements

## Getting Started

1. Configure API credentials
2. Start the daemon backend
3. Launch TUI frontend
4. Connect to broker and monitor accounts
