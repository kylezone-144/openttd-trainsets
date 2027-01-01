class PennsyCheck extends AIController {}

function PennsyCheck::Start() {
    SetCommandDelay(1);
    try {
        Verify();
    } catch (error) {
        AICompany.SetName("PRR ERR " + error.tostring().slice(0, min(20, error.tostring().len())));
    }
    while (true) Sleep(500);
}

function PennsyCheck::Verify() {
    local roster = @@ROSTER@@;
    local names = {}, engines = {};
    foreach (id, _ in AIEngineList(AIVehicle.VT_RAIL)) {
        local name = AIEngine.GetName(id);
        if (name != null) names[name] <- id;
    }
    foreach (v in roster) {
        if (!(v[1] in names)) throw "missing " + v[0];
        local e = names[v[1]];
        if (v[2] > 0 && AIEngine.GetPower(e) != v[2]) throw "power " + v[0];
        if (v[3] > 0 && AIEngine.GetCapacity(e) != v[3]) throw "capacity " + v[0];
        engines[v[0]] <- e;
    }
    AIRail.SetCurrentRailType(AIEngine.GetRailType(engines[27]));
    AICompany.SetLoanAmount(AICompany.GetMaxLoanAmount());
    local depot = null;
    for (local x = 10; x < 110 && depot == null; x++) {
        for (local y = 10; y < 110; y++) {
            local t = AIMap.GetTileIndex(x,y);
            local clear = true;
            for (local j=0; j<=6; j++) {
                if (AITile.GetSlope(t+j) != AITile.SLOPE_FLAT || !AITile.IsBuildable(t+j)) {
                    clear = false;
                    break;
                }
            }
            if (clear && AIRail.BuildRailDepot(t, t+1)) {depot = t; break;}
        }
    }
    if (depot == null) throw "no depot";
    for (local j=1; j<=6; j++)
        if (!AIRail.BuildRailTrack(depot+j, AIRail.RAILTRACK_NE_SW)) throw "track failed";
    foreach (i, e in engines) {
        local u = AIVehicle.BuildVehicle(depot,e);
        if (!AIVehicle.IsValidVehicle(u)) throw "purchase " + i;
        if (!AIVehicle.SellVehicle(u)) throw "sale " + i;
    }
    local trial = @@CONSIST@@;
    local train = AIVehicle.BuildVehicle(depot, engines[trial[0]]);
    if (!AIVehicle.IsValidVehicle(train)) throw "lead unit";
    for (local j = 1; j < trial.len(); j++) {
        local coach = AIVehicle.BuildVehicle(depot, engines[trial[j]]);
        if (!AIVehicle.IsValidVehicle(coach)) throw "coach " + j;
        if (!AIVehicle.MoveWagon(coach, 0, train, AIVehicle.GetNumWagons(train)-1)) throw "couple " + j;
    }
    local seats = AIVehicle.GetCapacity(train, AIEngine.GetCargoType(engines[130]));
    if (seats != @@SEATS@@ || AIVehicle.GetNumWagons(train) != trial.len()) throw "seats " + seats;
    if (!AIVehicle.StartStopVehicle(train)) throw "start";
    for (local i=0; i<180 && AIVehicle.GetLocation(train)<depot+3; i++) Sleep(2);
    if (AIVehicle.GetLocation(train)<depot+3) throw "no movement";
    AICompany.SetName("PRR PASS " + roster.len() + " " + seats);
}
