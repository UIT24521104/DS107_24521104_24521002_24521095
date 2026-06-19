export interface Product {
  product_id: number;
  name: string;
  price: number;
  flag: number;
  cb_option: number;
  is_set_bo: number;
  is_ao: number;
  is_quan: number;
  for_men: number;
  for_women: number;
  is_unisex: number;
  mat_cotton: number;
  mat_lua_kate: number;
  mat_dui: number;
  style_form_rong: number;
  style_ke_caro: number;
  has_freesize: number;
  created_at: string;
}

export interface ProductCreate {
  name: string;
  price: number;
  flag?: number;
  cb_option?: number;
  is_set_bo?: number;
  is_ao?: number;
  is_quan?: number;
  for_men?: number;
  for_women?: number;
  is_unisex?: number;
  mat_cotton?: number;
  mat_lua_kate?: number;
  mat_dui?: number;
  style_form_rong?: number;
  style_ke_caro?: number;
  has_freesize?: number;
}

export interface ScoreInsight {
  score: number;
  percentile: number;
  rank: number;
  tier: "poor" | "average" | "good";
  tier_label: string;
  top_percent: number;
  description: string;
  delta_engagement: number | null;
  score_delta: number | null;
}

export interface PredictionScores {
  score_cmt: number;
  score_liked: number;
  cmt: ScoreInsight;
  liked: ScoreInsight;
}

export interface EventCreate {
  product_id: number;
  timestamp: string;
  historical_sold: number;
  liked_count: number;
  cmt_count: number;
  stock: number;
  rating_star: number;
  rating_count: number;
  one_rating: number;
  two_rating: number;
  three_rating: number;
  four_rating: number;
  five_rating: number;
}

export interface Event {
  event_id: number;
  product_id: number;
  timestamp: string;
  historical_sold: number;
  liked_count: number;
  cmt_count: number;
  stock: number;
  rating_star: number;
  rating_count: number;
  one_rating: number;
  two_rating: number;
  three_rating: number;
  four_rating: number;
  five_rating: number;
  created_at: string;
}

export interface DashboardSummary {
  current_sold: number;
  current_stock: number;
  obs_rank: number;
}

export interface HistoryPoint {
  timestamp: string;
  historical_sold: number;
  liked_count: number;
  cmt_count: number;
  stock: number;
}

export interface DashboardResponse {
  product: Product;
  summary: DashboardSummary;
  history: HistoryPoint[];
}

export interface AnalyzeResponse {
  product: Product;
  summary: DashboardSummary;
  history: HistoryPoint[];
  prediction: PredictionScores;
}

export interface HealthResponse {
  status: string;
  model_loaded: boolean;
  version?: string;
  model_type?: string;
  n_features?: number;
  targets?: string[];
  cold_start_supported?: boolean;
}
