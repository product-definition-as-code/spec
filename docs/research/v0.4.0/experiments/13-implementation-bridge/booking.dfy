// Handwritten interpretation of BR-A / TERM-A / LC-A / UC-A. No axioms or assume.
// 0=requested, 1=confirmed, 2=cancelled, 3=expired; op 0=confirm,1=cancel,2=expire.
predicate Inv(capacity: int, used: int, state: int, footprint: int)
{
  capacity > 0 && footprint > 0 && 0 <= used <= capacity && 0 <= state <= 3 &&
  (state == 1 ==> used >= footprint)
}

predicate Enabled(capacity: int, used: int, state: int, days: int,
                  footprint: int, lead: int, op: int)
{
  if op == 0 then state == 0 && 0 <= days <= lead && used + footprint <= capacity
  else state == 1
}

method Step(capacity: int, used: int, state: int, days: int, owner: int,
            footprint: int, lead: int, op: int)
  returns (accepted: bool, nextUsed: int, nextState: int, nextOwner: int)
  requires Inv(capacity, used, state, footprint)
  requires lead >= 0 && 0 <= op <= 2
  ensures accepted == Enabled(capacity, used, state, days, footprint, lead, op)
  ensures Inv(capacity, nextUsed, nextState, footprint)
  ensures nextOwner == owner
  ensures nextUsed == (if accepted then (if op == 0 then used + footprint else used - footprint) else used)
  ensures nextState == (if accepted then (if op == 0 then 1 else if op == 1 then 2 else 3) else state)
{
  accepted := Enabled(capacity, used, state, days, footprint, lead, op);
  nextUsed, nextState, nextOwner := used, state, owner;
  if accepted {
    if op == 0 {
      nextUsed := used + footprint;
      nextState := 1;
    } else {
      nextUsed := used - footprint;
      nextState := if op == 1 then 2 else 3;
    }
  }
}
