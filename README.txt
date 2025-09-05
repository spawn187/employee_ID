Employee ID Sync App

Ez egy Azure Function alapú szinkronizációs alkalmazás, amely a Microsoft Entra ID (korábban Azure AD) felhasználóinak EmployeeId attribútumát kinyeri, és továbbítja egy másik alkalmazásnak (REST API-n keresztül).
Célja, hogy automatizáltan, biztonságosan és ütemezetten integrálja a felhasználói adatokat.

 Funkciók

Felhasználók employeeId attribútumának lekérdezése az Microsoft Graph API-ból

Támogatja a teljes és delta (változásalapú) szinkronizációt

Adatok továbbítása egy külső alkalmazás API-jába

Azure Managed Identity használata → nincs jelszó vagy kliens titok

Naplózás és monitorozás az Application Insights-szal

 Technológiák

Azure Functions (Python runtime)

Microsoft Graph API

Azure Identity / Managed Identity

Requests könyvtár REST hívásokhoz

 Előkészületek

Azure Function App létrehozása (Python 3.10+, Linux host).

Kapcsold be a System-assigned Managed Identity-t.

Adj jogosultságokat a Graph API-hoz az identity-nek:

User.Read.All (Application) – minimum szükséges

vagy Directory.Read.All (Application) – ha több mezőt olvasnál

Admin consent engedélyezése.

Konfiguráld az alkalmazás beállításait az App Settings-ben: