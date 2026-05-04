import { Alert, Loader, Stack } from '@mantine/core';
import type { ReactNode } from 'react';

export function StateView({
  isLoading,
  error,
  children,
}: {
  isLoading: boolean;
  error: unknown;
  children: ReactNode;
}) {
  if (isLoading) {
    return <Loader />;
  }

  if (error) {
    return <Alert color="red">{error instanceof Error ? error.message : 'Request failed'}</Alert>;
  }

  return <Stack>{children}</Stack>;
}
