
#include <demofile.h>
#include <console.h>
#include <utlbuffer.h>
#include <cmd.h>
#include "interlope_utils.cpp"
#ifdef WIN32
	#include <windows.h>
	#include <winhttp.h>
	#include <iostream>
	#include <unordered_map>
	#include <algorithm>
	#include <sstream>
    #include <fstream>
    #include <string>
	#pragma comment(lib, "winhttp.lib")
#endif
// FUCK
#ifndef INTERLOPE_SERVER_HOST
    #define INTERLOPE_SERVER_HOST = "127.0.0.1"
#endif
#ifndef INTERLOPE_SERVER_PORT
    #define INTERLOPE_SERVER_PORT = 5000
#endif

std::wstring GetNextFileName()
{
    std::wstring name = L"data";
    std::wstring demo_path = name + L".dem";
    for (int i = 2; GetFileAttributesW(demo_path.c_str()) != INVALID_FILE_ATTRIBUTES; ++i)
    {
        name = L"data" + std::to_wstring(i) + L".dem";
    }
    return name;
}


bool Download_File(const wchar_t* host, INTERNET_PORT port, const wchar_t* path, const wchar_t* output, const wchar_t* headers = nullptr, bool https = false)
{
    HINTERNET hReq = WinHttpOpen(L"Source 8/0", WINHTTP_ACCESS_TYPE_DEFAULT_PROXY, 0, 0, 0);
    HINTERNET ConnectReq = hReq ? WinHttpConnect(hReq, host, port, 0) : 0;
    HINTERNET OPENReq = ConnectReq ? WinHttpOpenRequest(ConnectReq, L"GET", path, 0, 0, 0, https ? WINHTTP_FLAG_SECURE : 0) : 0;
    DWORD hlen = headers ? static_cast<DWORD>(wcslen(headers)) : 0;
    bool ok = OPENReq && WinHttpSendRequest(OPENReq, headers, hlen, 0, 0, 0, 0) && WinHttpReceiveResponse(OPENReq, 0);
    std::ofstream out(output, std::ios::binary);

    char buf[8192];
    DWORD n = 0;
    while (ok && WinHttpReadData(OPENReq, buf, sizeof(buf), &n) && n > 0)
    {
        out.write(buf, n);
    }
    
    if (OPENReq) 
    {
        WinHttpCloseHandle(OPENReq);
    }
    if (ConnectReq) 
    {
        WinHttpCloseHandle(ConnectReq);
    }
    if (hReq) 
    {
        WinHttpCloseHandle(hReq);
    }
    return ok && out.good();
}
// bool add_header(HINTERNET hReq, const char *header_n, const char *key)
// {
//     std::wstring header = header_n + L": " + key;

//     return WinHttpAddRequestHeaders(hReq, header.c_str(), static_cast<DWORD>, WINHTTP_ADDREQ_FLAG_ADD | WINHTTP_ADDREQ_FLAG_REPLACE) =! false;
// }

// bool pull_demo(const char *gamename)
// {
//     std::vector<BYTE> tempBuffer;
//     #ifdef WIN32
//         HINTERNET hSession = WinHttpOpen(
//             L"Source 8/0", 
//             WINHTTP_ACCESS_TYPE_DEFAULT_PROXY,
//             WINHTTP_NO_PROXY_NAME, 
//             WINHTTP_NO_PROXY_BYPASS, 
//             0
//         );

//         if (!hSession) {
//             return false;
//         }
//         wchar_t ip_unicode[16];
//         MultiByteToWideChar(CP_ACP, 0, INTERLOPE_SERVER_HOST, -1, ip_unicode, 16);
//         int port = INTERLOPE_SERVER_PORT;

//         HINTERNET hConnect = WinHttpConnect(
//             hSession, 
//             ip_unicode,
//             port,
//             0
//         );

//         if (!hConnect) {
//             WinHttpCloseHandle(hSession);
//             return false;
//         }

//         HINTERNET hRequest = WinHttpOpenRequest(
//             hConnect,
//             L"GET",
//             L"/pull",
//             NULL,
//             WINHTTP_NO_REFERER,
//             WINHTTP_DEFAULT_ACCEPT_TYPES,
//             0
//         );

//         if (!hRequest) {
//             WinHttpCloseHandle(hConnect);
//             WinHttpCloseHandle(hSession);
//             return false;
//         }
//         if (!add_header(hRequest, "Gamename", gamename))
//         {
//             return false;
//         }
//         BOOL bResults = WinHttpSendRequest(
//             hRequest,
//             WINHTTP_NO_ADDITIONAL_HEADERS,
//             0,
//             WINHTTP_NO_REQUEST_DATA,
//             0,
//             0,
//             0
//         );
        
//         if (!bResults) {
//             WinHttpCloseHandle(hRequest);
//             WinHttpCloseHandle(hConnect);
//             WinHttpCloseHandle(hSession);
//             return false;
//         }

//         bResults = WinHttpReceiveResponse(hRequest, NULL);
//         if (!bResults) {
//             WinHttpCloseHandle(hRequest);
//             WinHttpCloseHandle(hConnect);
//             WinHttpCloseHandle(hSession);
//             return false;
//         }

//         DWORD dwSize = 0;
//         DWORD dwDownloaded = 0;

//         do {
//             if (!WinHttpQueryDataAvailable(hRequest, &dwSize)) {
//                 break;
//             }

//             if (dwSize == 0) break;

//             tempBuffer.resize(tempBuffer.size() + dwSize);
//             if (!WinHttpReadData(
//                 hRequest,
//                 &tempBuffer[tempBuffer.size() - dwSize],
//                 dwSize,
//                 &dwDownloaded
//             )) {
//                 break;
//             }
//         } while (dwSize > 0);

//         WinHttpQueryHeaders(
//             hRequest,
//             WINHTTP_QUERY_RAW_HEADERS_CRLF,
//             WINHTTP_HEADER_NAME_BY_INDEX,
//             NULL,
//             &dwSize,
//             WINHTTP_NO_HEADER_INDEX
//         );

//         wchar_t* headers = new wchar_t[dwSize / sizeof(wchar_t)];

//         if (!WinHttpQueryHeaders(
//             hRequest,
//             WINHTTP_QUERY_RAW_HEADERS_CRLF,
//             WINHTTP_HEADER_NAME_BY_INDEX,
//             headers,
//             &dwSize,
//             WINHTTP_NO_HEADER_INDEX
//         )) {
//             return false;
//         }

//         std::unordered_map<std::wstring, std::wstring> headersMap = parse_headers(headers);
        
//         delete[] headers;
//         WinHttpCloseHandle(hRequest);
//         WinHttpCloseHandle(hConnect);
//         WinHttpCloseHandle(hSession);

//         int size = WideCharToMultiByte(
//             CP_UTF8,
//             0,
//             headersMap[L"msg"].c_str(),      
//             -1,
//             nullptr,            
//             0,
//             nullptr,
//             nullptr
//         );

//         std::string msg(size, 0);
//         WideCharToMultiByte(
//             CP_UTF8, 0,
//             headersMap[L"msg"].c_str(), -1,
//             &msg[0], size,
//             nullptr, nullptr
//         );
//         if (tempBuffer.empty()) {
//             ConMsg("No data received\n");
//             return false;
//         }
//     #endif
//     ConMsg("extracting data from terminal\n");
	

	
// 	ConMsg("message from server administrator : ");
// 	ConMsg(msg.c_str());
// 	//ConMsg("\nPlaying demo from s.interlope.pull.\n");

//     return true;

// }
    