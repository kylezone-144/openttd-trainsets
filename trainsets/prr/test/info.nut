class PennsyInfo extends AIInfo {
    function GetAuthor()      { return "Electric Lines"; }
    function GetName()        { return "PennsyCheck"; }
    function GetShortName()   { return "PNEC"; }
    function GetDescription() { return "Disposable PRR roster acceptance test."; }
    function GetVersion()     { return 1; }
    function GetDate()        { return "2026-01-01"; }
    function CreateInstance() { return "PennsyCheck"; }
    function GetAPIVersion()  { return "14"; }
}
RegisterAI(PennsyInfo());
