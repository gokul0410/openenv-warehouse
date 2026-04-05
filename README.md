# Smart Warehouse OpenEnv

## Description
This environment simulates a warehouse robot navigating to deliver items.

## Actions
0 - up  
1 - down  
2 - left  
3 - right  

## Observation
- Agent position
- Goal position
- Obstacles

## Reward
- 1.0 → goal reached
- 0.1 → progress
- 0.0 → failure

## Levels
- Easy
- Medium
- Hard

## Run
```bash
python run.py

## Inference
Run:
python inference.py