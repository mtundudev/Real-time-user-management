# TeamHub Product Vision

## 1. Product summary

**TeamHub** is a team and organization management platform intended to help small groups keep membership, access permissions, invitations, and important updates in one reliable place.

**Tagline:** Bring your team together.

The initial target segment to validate is student clubs, associations, and small teams. This is a starting hypothesis, not a claim that demand has already been proven.

## 2. The user problem

A small organization may use a spreadsheet to list members, chat messages to invite people, and informal knowledge to decide who is allowed to manage information. This makes common tasks harder than they need to be:

- A team cannot easily tell who is an active member.
- Membership and role changes may not be reflected consistently.
- New members require manual coordination.
- Important announcements can disappear in chat history.
- Access rules become risky as the number of members grows.

TeamHub should make these workflows clear and auditable without requiring an organization to operate complex enterprise software.

## 3. Target users and their jobs

### Organization owner
- Create and configure an organization workspace.
- Appoint trusted administrators.
- Maintain control of membership and access.

### Organization administrator
- Invite members and manage membership status.
- Assign organization-level roles within the permissions granted by the owner.
- Publish important team updates.

### Member
- Access their own profile and the organizations they belong to.
- See relevant team information and announcements.
- Review notifications and mark them as read.

### Platform operator
- Maintain the service and handle operational issues.
- Have explicitly defined platform-level privileges.
- Use privileged support access carefully, with auditability where sensitive organization data is involved.

## 4. Product promise

TeamHub should provide one dependable place to answer:

1. Who belongs to this organization?
2. What is each member allowed to do here?
3. How does a new member join?
4. Where can members find important updates?
5. Can we prove that one organization cannot access another organization's private data?

The first release should prioritize these core workflows over advanced analytics, chat, or decorative dashboard features.

## 5. MVP scope

The intended MVP is organized around a complete organization-membership workflow.

### A. Accounts and authentication
- Register and authenticate users.
- Protect credentials and account data.
- Provide a clear current-user profile.
- Reject invalid authentication and unauthorized actions consistently.

### B. Organizations and membership
- Create an organization with an owner.
- List only organizations the signed-in user belongs to, unless a platform-level operational permission explicitly allows otherwise.
- Invite a person or allow an existing user to join through a controlled invitation flow.
- Track membership status, such as invited, active, and removed.
- Assign roles within an organization.
- Prevent duplicate memberships and invalid invitation transitions.
- Ensure a user removed from an organization loses that organization's access.

### C. Member directory
- List members for one organization only.
- Show the minimum useful profile fields.
- Support pagination before lists become unbounded.
- Allow authorized administrators to change roles or membership status.
- Prevent members from escalating their own privileges.

### D. Team updates and notifications
- Let authorized members publish organization-level announcements.
- Persist notifications so users can retrieve them after logging in again.
- Track read/unread state.
- Add real-time delivery only after persistent notification behavior is reliable.

The exact MVP boundary will be finalized after inspecting the existing code and validating the workflow with potential users. Do not implement every item in one issue; each issue should deliver one complete feature and be selected only when the preceding work has been merged.

## 6. What is implemented today?

The repository currently provides the initial FastAPI user-management foundation: registration, password hashing, JWT login, current-user dependency, user/role persistence, user-management routes, SQLAlchemy, and Alembic configuration.

The repository does **not yet** represent the complete product described here. In particular, organization workspaces, organization-scoped memberships, invitation lifecycle, announcements, persistent notifications, and authenticated real-time delivery must not be advertised as implemented until code and tests prove they exist.

The current active task is [Issue #23: Fix role-based authorization and secure user-management access](https://github.com/mtundudev/Real-time-user-management/issues/23). The foundation must enforce its access rules correctly before it is extended into a multi-organization product.

## 7. Domain and authorization principles

### Separate identity from membership
A user account represents a person. Membership represents that person's relationship to a specific organization. Do not use a global role assignment as a substitute for organization membership.

### Scope organization data
Every organization-owned query and mutation must be scoped to the organization in which the user is authorized. Never trust an organization ID supplied by the client without checking membership and permission.

### Distinguish role levels
- **Platform-level roles** control explicitly defined service-wide operations.
- **Organization-level roles** apply only inside a particular organization and must be associated with that organization's membership.

An organization administrator in Organization A must not automatically become an administrator in Organization B. Platform-level support access should be narrowly defined and reviewed separately from normal organization administration.

### Keep the database as the source of truth
Persist membership, invitation, announcement, and notification state in PostgreSQL. WebSocket delivery is best-effort communication, not proof that a notification was stored or read.

### Model state transitions explicitly
For example, an invitation should not be accepted twice, a removed member should not retain access, and a notification should not be marked as belonging to a different user. Enforce these rules in the backend, not only in the frontend.

## 8. Target architecture

- **FastAPI routers:** HTTP transport, request validation, status codes.
- **Dependencies:** authenticated identity, database session, and permission checks.
- **Services:** application rules and state transitions.
- **SQLAlchemy models and PostgreSQL:** durable domain state.
- **Alembic:** controlled schema evolution.
- **Pytest and FastAPI test client:** regression tests for normal and forbidden behavior.
- **Authenticated WebSockets:** live delivery after durable notification workflows exist.
- **Redis Pub/Sub:** optional cross-worker live-event fan-out if deployment topology requires it.

This is the intended direction, not a claim that every component already exists. Avoid adding Redis, background workers, or other infrastructure until a concrete requirement justifies the complexity.

## 9. Product validation plan

Before broadening the MVP, speak with a small number of student clubs, associations, or small teams.

Ask them to describe their current process rather than asking only whether they like the idea:

- How do you keep the member list up to date?
- Who can add or remove members?
- How are invitations handled?
- Where are announcements posted?
- What mistakes or delays happen most often?
- What tools are already used, and what would make switching worthwhile?

Record recurring pain points, show a small prototype or workflow, and ask whether they would actually try it. Do not assume willingness to pay until it has been tested directly.

## 10. Success criteria for an early pilot

A small pilot should be able to demonstrate that:

- An organization owner can create and manage a workspace.
- A new member can join through a valid invitation.
- Members can see only organizations they belong to.
- An organization administrator can manage members within their permitted scope.
- A member cannot grant themselves higher privileges.
- Removing a member immediately prevents further access to that organization.
- Important announcements and notifications remain available after a user reconnects.
- Automated tests cover both allowed actions and denied access across organization boundaries.

These are product acceptance goals for future features, not claims about the current codebase.

## 11. Explicit non-goals for the first MVP

Do not build these unless validated users or technical requirements justify them:

- A full chat or social network.
- Complex enterprise billing and subscription plans.
- Microservices.
- Kubernetes.
- Redis caching without measured need.
- Real-time features before durable notification behavior is correct.
- Advanced analytics before the core member workflow works.

## 12. Delivery and review policy

- Work on one feature at a time.
- Keep each issue self-contained: problem, objective, scope, learning guidance, implementation expectations, security and edge cases, acceptance criteria, tests, and Git workflow.
- Create or activate the next feature issue only after the current feature has been implemented, reviewed, tested, and merged.
- Use focused branches from `dev` and pull requests targeting `dev`.
- Report test results honestly; do not mark a check as passed without running it.
- Update this document when product decisions change.

## 13. Open product questions

These questions should be answered with user feedback and implementation evidence rather than assumptions:

- Should an organization be able to invite a person who has not registered yet?
- Is email the right invitation channel for the first pilot, or should the first version use shareable invitation links?
- Which membership states are genuinely needed by the first target users?
- Which announcements require a notification, and which can simply appear in a feed?
- What data should an organization owner be able to export or delete?
- What privacy and retention rules should apply to member data?

Resolve the questions that block a specific feature before creating its implementation issue.
