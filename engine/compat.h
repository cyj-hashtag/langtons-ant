// AVX2 replacements for the few AVX-512 operations used by the engine
#pragma once
#include <immintrin.h>
#include <cstdint>
#if !defined(__AVX512F__)
struct X512{ __m256i a,b; };
static inline X512 x_load(const void*p){ return {_mm256_loadu_si256((const __m256i*)p),_mm256_loadu_si256((const __m256i*)p+1)}; }
static inline void x_store(void*p,X512 v){ _mm256_storeu_si256((__m256i*)p,v.a); _mm256_storeu_si256((__m256i*)p+1,v.b); }
static inline X512 x_and(X512 x,X512 y){ return {_mm256_and_si256(x.a,y.a),_mm256_and_si256(x.b,y.b)}; }
static inline X512 x_set8(char c){ __m256i v=_mm256_set1_epi8(c); return {v,v}; }
static inline X512 x_set64(long long c){ __m256i v=_mm256_set1_epi64x(c); return {v,v}; }
static inline X512 x_setr64(long long a,long long b,long long c,long long d,long long e,long long f,long long g,long long h){ return {_mm256_setr_epi64x(a,b,c,d),_mm256_setr_epi64x(e,f,g,h)}; }
static inline X512 x_srlv64(X512 x,X512 y){ return {_mm256_srlv_epi64(x.a,y.a),_mm256_srlv_epi64(x.b,y.b)}; }
static inline X512 x_srli32(X512 x,int n){ return {_mm256_srli_epi32(x.a,n),_mm256_srli_epi32(x.b,n)}; }
static inline X512 x_mullo32(X512 x,X512 y){ return {_mm256_mullo_epi32(x.a,y.a),_mm256_mullo_epi32(x.b,y.b)}; }
static inline __m256i x_look(__m256i lo1,__m256i hi1,__m256i lo2,__m256i hi2,__m256i i){ // 32-entry dword table
    __m256i r0=_mm256_permutevar8x32_epi32(lo1,i),r1=_mm256_permutevar8x32_epi32(hi1,i),r2=_mm256_permutevar8x32_epi32(lo2,i),r3=_mm256_permutevar8x32_epi32(hi2,i); __m256 s3=_mm256_castsi256_ps(_mm256_slli_epi32(i,28)),s4=_mm256_castsi256_ps(_mm256_slli_epi32(i,27));
    __m256 u=_mm256_blendv_ps(_mm256_castsi256_ps(r0),_mm256_castsi256_ps(r1),s3),v=_mm256_blendv_ps(_mm256_castsi256_ps(r2),_mm256_castsi256_ps(r3),s3); return _mm256_castps_si256(_mm256_blendv_ps(u,v,s4)); }
static inline X512 x_perm2(X512 t0,X512 i,X512 t1){ return {x_look(t0.a,t0.b,t1.a,t1.b,i.a),x_look(t0.a,t0.b,t1.a,t1.b,i.b)}; }
static inline unsigned x_mcmpeq32(unsigned m,X512 x,X512 y){ unsigned r=(unsigned)_mm256_movemask_ps(_mm256_castsi256_ps(_mm256_cmpeq_epi32(x.a,y.a)))|((unsigned)_mm256_movemask_ps(_mm256_castsi256_ps(_mm256_cmpeq_epi32(x.b,y.b)))<<8); return r&m; }
#define __m512i X512
#define _mm512_load_si512 x_load
#define _mm512_loadu_si512 x_load
#define _mm512_store_si512 x_store
#define _mm512_storeu_si512 x_store
#define _mm512_and_si512 x_and
#define _mm512_set1_epi8 x_set8
#define _mm512_set1_epi64 x_set64
#define _mm512_setr_epi64 x_setr64
#define _mm512_srlv_epi64 x_srlv64
#define _mm512_srli_epi32 x_srli32
#define _mm512_mullo_epi32 x_mullo32
#define _mm512_permutex2var_epi32 x_perm2
#define _mm512_mask_cmpeq_epi32_mask x_mcmpeq32
#endif
