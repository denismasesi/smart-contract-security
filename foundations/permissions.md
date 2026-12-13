[Foundations](README.md) / Authorization

# Who can change a fee?

A fee change has two independent questions. Who can propose the new rate? Who can make it effective?

In this fictional exercise, different people hold the **editor** and **approver** roles. A reader can see the current rate. The editor can suggest a new rate. Only the approver can accept an existing proposal. A proposal cannot change the current rate by itself.

| Action | Reader | Editor | Approver |
| --- | :---: | :---: | :---: |
| Read active rate | Yes | Yes | Yes |
| Propose a rate | No | Yes | No |
| Accept a pending rate | No | No | Yes |

## Trace the decision

Start with an active rate of 20 basis points and no pending change. One basis point is 0.01 percentage points.

1. An editor proposes 25. The active rate stays at 20 and the pending rate becomes 25.
2. A reader tries to approve it. The model declines the request and both values stay as they were.
3. An approver accepts the proposal. The active rate becomes 25 and the pending field clears.

**What should happen if the editor gives up the role?** The table says who can propose a change. It leaves open whether a proposal made before a role change should survive. I would document that policy before writing a test for it.

[OpenZeppelin’s access control guide](https://docs.openzeppelin.com/contracts/5.x/access-control) explains how roles can represent separate permissions. This example adds its own approval policy.

[Apply the permission checklist](../checklists/permissions.md)
