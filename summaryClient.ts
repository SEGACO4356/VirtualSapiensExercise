export interface SummaryRequest {
  text: string;
}

export interface SummaryResponse {
  summary: string;
  timestamp: string;
  wordCount: number;
}

interface ApiResponse {
  summary: string;
  timestamp: string;
  word_count: number;  
}

/**
 * @param baseUrl 
 * @param payload
 * @returns 
 * @throws 
 * 
 * @example
**/

export interface GetSummaryParams {
  id: string;
}

/**

 * 
 * @param baseUrl 
 * @param params 
 * @returns 
**/


export async function getSummary(
  baseUrl: string,
  params: GetSummaryParams
): Promise<SummaryResponse> {
  const url = `${baseUrl}/summaries/${params.id}`;
  
  const response = await fetch(url, {
    method: 'GET',
    headers: {
      'Accept': 'application/json',
    },
  });
  
  if (!response.ok) {
    throw new Error(
      `API request failed: ${response.status} ${response.statusText}. URL: ${url}`
    );
  }
  
  const data: ApiResponse = await response.json();
  
  return {
    summary: data.summary,
    timestamp: data.timestamp,
    wordCount: data.summary ? data.summary.split(' ').filter(Boolean).length : 0,
  };
}


export async function healthCheck(baseUrl: string): Promise<boolean> {
  try {
    const response = await fetch(`${baseUrl}/health`);
    return response.ok;
  } catch {
    return false;
  }
}

