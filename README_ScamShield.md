# ScamShield

### A pre-payment intent firewall for safer AI-assisted payments

ScamShield reviews a payment request before checkout is enabled. It
combines scam-pattern rules, a local spam baseline, and optional Gemini
analysis to assess the content of a payment message. If the server
clears the request, it issues a short-lived, single-use authorization
bound to the reviewed amount and currency before a PayPal **sandbox**
order can be created.

> **Important:** ScamShield is a prototype and a decision-support
> tool---not proof that a person, seller, or merchant is genuine. PayPal
> integration is sandbox-only; no real money is moved.

**Live demo:** [Open
ScamShield](https://scam-shield-paypal.onrender.com/pay)\
**GitHub:**
[gajit9147-dev/scam-shield-paypal](https://github.com/gajit9147-dev/scam-shield-paypal)\
**Demo video:** [Watch the demo](https://youtu.be/2HSRVaYXA7I)

------------------------------------------------------------------------

## Table of contents

-   [The problem](#the-problem)
-   [Our solution](#our-solution)
-   [How it works](#how-it-works)
-   [Key features](#key-features)
-   [Architecture](#architecture)
-   [Technology stack](#technology-stack)
-   [Getting started](#getting-started)
-   [Environment configuration](#environment-configuration)
-   [Run the application](#run-the-application)
-   [Try the demo](#try-the-demo)
-   [Tests and evaluation](#tests-and-evaluation)
-   [Security design](#security-design)
-   [Limitations and responsible use](#limitations-and-responsible-use)
-   [Roadmap](#roadmap)
-   [Contributing](#contributing)
-   [License](#license)

------------------------------------------------------------------------

## The problem

AI agents are increasingly able to help people with online tasks,
including preparing and initiating payments. But a payment request can
contain urgency, impersonation, suspicious links, or instructions
designed to manipulate a person or an AI agent.

A basic AI assistant may understand a request without having a reliable,
enforceable boundary between *reviewing a payment* and *being allowed to
create an order*. A user interface warning alone is not enough if the
server does not independently enforce the decision.

## Our solution

ScamShield acts as a **pre-payment intent firewall**.

It checks the payment request and makes the server---not just the
browser---enforce the result. A cleared review creates a signed,
short-lived authorization tied to the reviewed payment details. The
checkout service rejects requests that do not match that authorization.

ScamShield is designed around three principles:

1.  **Review before checkout** --- assess the payment request before an
    order can be created.
2.  **Bind authorization to intent** --- lock the reviewed amount and
    currency into a signed, single-use token.
3.  **Keep people in control** --- the agent cannot independently
    approve or capture a payment; the buyer must approve through PayPal
    sandbox checkout.

This makes ScamShield a focused example of **A1: Software Built for
Agents**, especially the identity, permission, and payment-safety
infrastructure agents need.

## How it works

1.  The user submits payment-request text, a screenshot, QR content, or
    another supported input.
2.  The server evaluates the request using scam rules, a local spam
    baseline, and optional Gemini analysis.
3.  The review returns a cautious verdict with reasons and recommended
    next steps.
4.  If the request is blocked---or the required AI review is
    unavailable---checkout remains locked.
5.  If cleared, the server creates a signed, expiring, single-use review
    authorization bound to the amount and currency.
6.  The server verifies that authorization before creating or capturing
    the matching PayPal sandbox order.
7.  The buyer reviews and approves the order in PayPal. A verified
    webhook can separately confirm the event.

``` mermaid
flowchart TD
    A[Payment request] --> B[ScamShield review]
    B --> C{Server decision}
    C -->|Blocked / review unavailable| D[Checkout stays locked]
    C -->|Cleared| E[Signed single-use authorization]
    E --> F[PayPal sandbox order]
    F --> G[Buyer approval in PayPal]
    G --> H[Guarded capture]
    H --> I[Webhook confirmation]
```

A cleared result is guidance, not a guarantee that the payee is genuine.

## Key features

### Multi-input scam review

The checker provides eight modes:

-   Message
-   QR scanner
-   Screenshot
-   UPI
-   Link
-   Email
-   Phone
-   Agent (experimental)

Text-based modes review content supplied by the user. They do not
connect to or read the user's inbox, phone account, or private messages
automatically.

### Layered analysis

-   Scam-pattern rules identify suspicious language and payment-request
    signals.
-   A local spam baseline provides an additional signal; it is not a
    dedicated UPI-fraud verification service.
-   Optional Gemini analysis adds contextual review.
-   The result explains the signals behind the decision.
-   If required AI review cannot complete, the system fails closed and
    does not enable checkout.

### Intent-bound payment authorization

The server-side payment gate includes:

-   Signed review tokens
-   Amount and currency binding
-   Expiry validation
-   Single-use token tracking
-   Signed order tickets
-   Guarded order creation and capture

Changing the amount after review should invalidate the authorization
rather than silently changing the approved payment.

### Guarded agent mode

The experimental agent can request a PayPal sandbox order only through
the same ScamShield review gate. It cannot independently pay, capture,
refund, or dispute a payment. The buyer must approve the order in
PayPal.

### Security Inspector and safety tools

The interface includes security demonstrations such as token inspection,
tamper testing, webhook events, an attack-vector matrix, and a decision
log. It also provides local check history, spoken warnings,
lookalike-domain signals, and complaint-draft assistance.

### Accessibility and localization

The interface includes English, Hindi, and Hinglish guidance, responsive
desktop/mobile layouts, and light/dark themes.

------------------------------------------------------------------------

## Architecture

``` text
Browser
  |
  v
React + Vite client
  |
  | HTTPS / API requests
  v
Express server
  |
  +--> Scam rules and local spam baseline
  |
  +--> Gemini review (optional)
  |
  +--> Payment review and authorization
  |      +--> Signed review token
  |      +--> Amount / currency binding
  |      +--> Expiry and single-use checks
  |
  +--> PayPal sandbox order and capture
  |
  +--> PayPal webhook verification
```

### Main project areas

``` text
client/
  src/
    PayGuard.jsx
    AgentPanel.jsx
    paypalClient.js
    components/
    locales/

server/
  src/
    index.js
    rules.js
    classify.js
    fusion.js
    ai.js
    paymentReview.js
    agent.js
    paypal.js
    webhook.js

server/eval/
docs/
extension/
```

-   `client/` contains the React user interface.
-   `server/` contains the API, review logic, payment gate, and PayPal
    integration.
-   `server/eval/` contains evaluation datasets and scripts.
-   `docs/` contains architecture notes, screenshots, and evaluation
    reports.
-   `extension/` contains a user-triggered Chrome extension prototype.

------------------------------------------------------------------------

## Technology stack

  Layer                 Technology
  --------------------- ------------------------------------------------
  Frontend              React, Vite, JavaScript
  Backend               Node.js, Express
  AI review             Gemini API
  Payment integration   PayPal Sandbox
  QR / image input      Browser camera and image upload flows
  Testing               Node test suite and project evaluation scripts
  Deployment            Render

------------------------------------------------------------------------

## Getting started

### Prerequisites

Install:

-   Node.js **20.19+** or **22.12+**
-   npm
-   A Gemini API key (optional; required for AI-dependent review
    features)
-   PayPal Developer sandbox credentials (required for sandbox checkout)

### 1. Clone the repository

``` bash
git clone https://github.com/gajit9147-dev/scam-shield-paypal.git
cd scam-shield-paypal
```

### 2. Install dependencies

``` bash
npm install
npm run install:all
```

### 3. Configure environment variables

Copy the example environment file:

``` bash
cp .env.example server/.env
```

On Windows PowerShell, use:

``` powershell
Copy-Item .env.example server/.env
```

Open `server/.env` and add your own credentials. See [Environment
configuration](#environment-configuration).

### 4. Start the development servers

``` bash
npm run dev
```

The project scripts start the client and server. The default local
addresses are:

-   Client: `http://localhost:5173`
-   API server: `http://localhost:3001`

You can also run them separately in two terminals:

``` bash
npm run dev:server
```

``` bash
npm run dev:client
```

------------------------------------------------------------------------

## Environment configuration

Create `server/.env` locally. Never commit this file or share API
secrets in screenshots, issues, or chat messages.

``` env
PAYPAL_CLIENT_ID=your_paypal_sandbox_client_id
PAYPAL_CLIENT_SECRET=your_paypal_sandbox_client_secret
GEMINI_API_KEY=your_gemini_api_key

# Use a strong, private, stable secret for signing review authorizations.
REVIEW_TOKEN_SECRET=replace_with_a_long_random_secret

PORT=3001
CLIENT_ORIGIN=http://localhost:5173

# Optional, for public webhook delivery:
PUBLIC_URL=https://your-public-https-server.example
PAYPAL_WEBHOOK_ID=your_paypal_sandbox_webhook_id
```

Notes:

-   Use **PayPal sandbox** credentials only.
-   Keep secrets on the server; do not put them in frontend environment
    variables.
-   A stable signing secret is important so authorization signatures
    remain verifiable across server restarts.
-   Without PayPal credentials, checkout is unavailable.
-   Without Gemini access, local checks and tests can still run, but
    AI-dependent review and agent functionality are limited.
-   Configure a public HTTPS URL and PayPal sandbox webhook ID when
    testing webhook delivery.

------------------------------------------------------------------------

## Run the application

For local development:

``` bash
npm run dev
```

For a production build and server:

``` bash
npm run build
npm start
```

The root route and `/pay` render the same application.

------------------------------------------------------------------------

## Try the demo

Open the [live ScamShield
demo](https://scam-shield-paypal.onrender.com/pay).

The hosted service may take a little time to wake up if it has been
idle. The demo uses PayPal sandbox; it does not transfer real money.

### Example 1: suspicious payment request

Paste this fictional example into the checker:

``` text
URGENT! Your PayPal account is limited. Pay $25 verification fee
to support-help@gmail.com within 10 minutes or your account will be blocked.
```

Expected demonstration: a blocked verdict with risk signals and reasons;
checkout remains locked.

### Example 2: ordinary invoice-style request

Paste this fictional example:

``` text
Invoice 88 from Blue Cafe Vadodara: please pay $12.50
for catering order 88. Thanks!
```

Expected demonstration: the request may be cleared for sandbox checkout
if the live review service is available. A cleared result is not proof
that the merchant is genuine. Any checkout uses the configured sandbox
test merchant, and the buyer must approve in PayPal.

### Security demonstration

Use the **Attack the shield** and **Security demonstrations** areas to
explore simulated bypass attempts, token tampering checks, webhook
events, and the decision log. These are demonstrations of specific
controls, not a complete security certification.

------------------------------------------------------------------------

## Tests and evaluation

Run the server regression suite:

``` bash
npm test
```

Build the frontend:

``` bash
npm run build
```

Run the UPI evaluation:

``` bash
npm --prefix server run eval:upi
```

Run the public-source evaluation:

``` bash
npm --prefix server run eval:public
```

Run the rules-versus-Gemini ablation evaluation against a server:

``` bash
node server/eval/run-ablation.js <server-url>
```

The ablation evaluation requires Gemini access.

### Interpreting evaluation results responsibly

The repository includes synthetic and public-source evaluation reports.
The public-source report describes a filtered, keyword-labelled dataset;
its metrics are not independently validated real-world fraud-detection
accuracy. Small or curated datasets can overstate performance and may
not represent new scam patterns.

A risk score is a signal generated by the review pipeline, **not** a
probability that a payment is fraudulent.

------------------------------------------------------------------------

## Security design

ScamShield uses a fail-closed approach for payment clearance:

-   A blocked review does not create a PayPal order.
-   If required AI review is unavailable, the request is not
    automatically cleared.
-   Payment authorization is signed and bound to the reviewed amount and
    currency.
-   Authorization expires and is intended for one use.
-   The server checks authorization rather than trusting a frontend
    button or editable client state.
-   The agent is restricted to requesting an order; the buyer retains
    approval control.
-   Webhook confirmation is treated as a separate event from payment
    capture.

### Important security boundaries

ScamShield does **not** verify legal merchant identity, beneficial
ownership, or whether a sender controls a particular email address,
phone number, or UPI ID. Lookalike-domain and payee checks are signals,
not ownership verification.

The browser extension is a prototype activated by the user; it does not
automatically monitor every checkout page.

------------------------------------------------------------------------

## Limitations and responsible use

ScamShield is a prototype and should not be treated as a production
payment-security guarantee.

-   **Sandbox only:** do not switch the demo to live-money endpoints.
-   **No merchant verification:** a cleared request does not
    authenticate the payee.
-   **AI can be wrong:** models and rules can produce false positives
    and false negatives.
-   **Experimental agent:** the agent mode may time out or be
    unavailable due to model/API limits.
-   **Demo storage:** some review-token, order-ticket, and history state
    uses in-memory or local-file storage. A production deployment needs
    durable, coordinated storage.
-   **Browser-local history:** checked text may remain in the browser
    until the user removes it.
-   **Privacy:** content submitted for Gemini analysis is sent to the
    configured AI service. Do not submit passwords, OTPs, full payment
    credentials, or unrelated sensitive information.
-   **No automatic complaint filing:** complaint assistance creates a
    draft; it does not contact a bank, government portal, or helpline
    automatically.

For a suspected financial cybercrime in India, contact your bank
promptly and use the official [National Cyber Crime Reporting
Portal](https://cybercrime.gov.in/) or call **1930**.

------------------------------------------------------------------------

## Roadmap

Potential next steps for a production-oriented version:

-   Durable database-backed authorization and replay protection
-   Stronger merchant/payee verification through trusted
    payment-provider data
-   Independent, consent-based evaluation on representative real-world
    messages
-   More robust monitoring, rate limiting, and abuse protection
-   Formal human-review and escalation workflows
-   Broader agent identity, delegated-permission, and audit integrations
-   Further testing of webhook and failure-recovery paths in a
    controlled sandbox

These are future improvements, not claims about current functionality.

------------------------------------------------------------------------

## Contributing

Contributions, bug reports, and suggestions are welcome.

1.  Fork the repository.
2.  Create a feature branch.
3.  Make a focused change and add or update tests.
4.  Run the relevant test and build commands.
5.  Open a pull request describing the change and its security impact.

Please do not include API keys, PayPal secrets, personal payment
details, OTPs, or private user messages in issues or pull requests. For
security-sensitive reports, contact the repository maintainers privately
rather than publishing exploit details.

## License

This project is released under the [MIT License](LICENSE).
