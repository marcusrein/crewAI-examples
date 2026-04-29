# ampersend + CrewAI Demo

CrewAI agents making autonomous payments via [ampersend](https://ampersend.ai) and the [x402](https://github.com/coinbase/x402) protocol.

An AI agent calls a paid API. ampersend handles the payment transparently and provides hard guardrails such as stops and limits on daily spending.

## How it works

1. CrewAI agent invokes the `get_joke` tool
2. Tool makes an HTTP request to a paid API
3. API returns `402 Payment Required`
4. ampersend's HTTP client intercepts, signs a USDC payment with your session key, and retries
5. Agent gets the response, unaware payment happened

## Running the script

- **Get credentials**: Create an agent and fund its wallet at the [ampersend dashboard](https://app.ampersend.ai)
- **Configure environment**: Copy `.env.example` to `.env` and add your smart account address and session key
- **Install dependencies**: Run `uv sync`
- **Execute the script**: Run `uv run python crew.py`

## What you can build from here

This demo calls a joke endpoint, but the pattern works for any [x402-enabled service](https://www.x402.org/ecosystem). Swap the endpoint and your agents can pay for compute, data feeds, ZK proofs, or other agent services.

ampersend's [platform](https://docs.ampersend.ai/platform/platform-overview) gives you controls on top of that:

- **Spending limits**: daily, monthly, and per-transaction caps per agent
- **Seller allowlists**: restrict which endpoints an agent can pay
- **Auto top-up**: keep agent wallets funded automatically
- **Analytics**: track spend and payment flows across your crew in real time
- **Agent registry**: discover and connect to other agents by protocol, reputation, and trust signals

Build a crew where each agent has its own wallet, its own budget, and its own allowlist. The agents do the work and you set the boundaries.

## Resources

- [Blog post: Give CrewAI agents a wallet and guardrails](https://www.ampersend.ai/blog/give-crewai-agents-a-wallet-and-guardrails)
- [Full demo repo](https://github.com/marcusrein/ampersend-crewai)
- [ampersend docs](https://docs.ampersend.ai)
- [x402 protocol](https://www.x402.org)

