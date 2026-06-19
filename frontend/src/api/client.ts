import axios from "axios";
import type {
  AnalyzeResponse,
  DashboardResponse,
  Event,
  EventCreate,
  HealthResponse,
  PredictionScores,
  Product,
  ProductCreate,
} from "../types";

const API_BASE = import.meta.env.VITE_API_URL ?? "/api";

const client = axios.create({
  baseURL: API_BASE,
  headers: { "Content-Type": "application/json" },
});

export const api = {
  health: () => client.get<HealthResponse>("/health").then((r) => r.data),

  listProducts: () => client.get<Product[]>("/products").then((r) => r.data),

  getProduct: (id: number) =>
    client.get<Product>(`/products/${id}`).then((r) => r.data),

  createProduct: (data: ProductCreate) =>
    client.post<{ product_id: number }>("/products", data).then((r) => r.data),

  listEvents: (productId: number) =>
    client.get<Event[]>(`/events/${productId}`).then((r) => r.data),

  createEvent: (data: EventCreate) =>
    client
      .post<{ event_id: number; prediction: PredictionScores }>("/events", data)
      .then((r) => r.data),

  getDashboard: (productId: number) =>
    client.get<DashboardResponse>(`/dashboard/${productId}`).then((r) => r.data),

  predict: (productId: number) =>
    client
      .post<PredictionScores>(`/predict/${productId}`)
      .then((r) => r.data),

  analyze: (productId: number) =>
    client.post<AnalyzeResponse>(`/analyze/${productId}`).then((r) => r.data),
};

export function formatPrice(price: number): string {
  return new Intl.NumberFormat("vi-VN", {
    style: "currency",
    currency: "VND",
  }).format(price);
}

export function formatNumber(n: number): string {
  return new Intl.NumberFormat("vi-VN").format(n);
}
